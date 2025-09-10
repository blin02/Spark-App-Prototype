from pathlib import Path

import pytest

import os
import shutil
import unittest

from pyspark.errors.exceptions.captured import AnalysisException
from pyspark.sql import SparkSession

from constant.spark_constants import DataFormat, WriteMode
from util import spark_util

TEST_APP_NAME = "PyTestSparkApp"

@pytest.fixture (scope="module")
def resource_dir():
    tests_dir_path = Path(__file__).parent.parent.parent.absolute()

    yield  tests_dir_path / "resources"

@pytest.fixture (scope="module")
def spark_session():
    yield spark_util.get_spark_session(TEST_APP_NAME)

@pytest.fixture (scope="module")
def df_sample_data(spark_session):
    # Sample valid data
    schema = ["donor_id", "campaign_id", "amount", "timestamp"]
    expected_data = [
        ("donor_1", "campain_1", "10", "2023-01-01T10:00:00Z"),
        ("donor_2", "campain_1", "10", "2023-01-01T11:00:00Z"),
        ("donor_3", "campain_1", "10", "2023-01-02T09:00:00Z"),
        ("donor_1", "campain_2", "10", "2023-02-01T10:00:00Z"),
        ("donor_2", "campain_2", "10", "2023-02-01T11:00:00Z"),
        ("donor_3", "campain_3", "10", "2023-02-01T10:00:00Z")
    ]

    yield spark_session.createDataFrame(expected_data, schema)


def test_get_spark_session(spark_session):
    assert isinstance(spark_session, SparkSession)
    assert spark_session.conf.get("spark.app.name") == TEST_APP_NAME
    assert spark_session.conf.get("spark.master") == "local[*]"

def test_read_dataframe_invalid_file_type(spark_session, resource_dir):

    file_type = "txt"
    file_path = f'{resource_dir}/donations_1.txt'
    #read_options = {"multiLine": 'True'}

    # Passing a text value (not even one of the DataFormat options) to the file_type
    with pytest.raises(AttributeError):
        df = spark_util.read_dataframe(spark=spark_session, source_path=file_path, file_type=file_type)

def test_read_dataframe_json(spark_session, df_sample_data, resource_dir):
    df_expected = df_sample_data

    file_type = DataFormat.JSON
    file_path = f'{resource_dir}/donations_1.json'
    read_options = {"multiLine": 'True'}

    df = spark_util.read_dataframe(spark=spark_session, source_path=file_path, file_type=file_type, read_options=read_options)

    assert df.count() == df_expected.count()
    assert df.exceptAll(df_expected)
    assert df_expected.exceptAll(df)

def test_read_dataframe_csv(spark_session, df_sample_data, resource_dir):
    df_expected = df_sample_data

    file_type = DataFormat.CSV
    file_path = f"{resource_dir}/donations_1.csv"

    df = spark_util.read_dataframe(spark=spark_session, source_path=file_path, file_type=file_type)

    assert df.count() == df_expected.count()
    assert df.exceptAll(df_expected)
    assert df_expected.exceptAll(df)

    #Test again with read options which will overwrite the default one for csv, result should be the same
    read_options = {"header": "True", "multiLine": "True"}
    df = spark_util.read_dataframe(spark=spark_session, source_path=file_path, file_type=file_type, read_options=read_options)

    assert df.count() == df_expected.count()
    assert df.exceptAll(df_expected)
    assert df_expected.exceptAll(df)

def test_read_dataframe_invalid_file_path(spark_session, resource_dir):
    file_type = DataFormat.JSON
    file_path = f'{resource_dir}/xyz.json'

    with pytest.raises(AnalysisException):
        df = spark_util.read_dataframe(spark=spark_session, source_path=file_path, file_type=file_type)


def test_write_dataframe_parquet(spark_session, df_sample_data, tmp_path):
    """
    Tests writing dataframe as parquet. It also reads back the saved parquet file using the read_dataframe function
    and verify the results. So this test actually tests the write_dataframe and read_dataframe for parquet format
    at the same time.
    """
    file_type = DataFormat.PARQUET
    file_path = f'{tmp_path}/test_write_dataframe_output.parquet'

    spark_util.write_dataframe(df=df_sample_data, dest_path=file_path, write_format=file_type)

    df_output = spark_util.read_dataframe(spark=spark_session, source_path=file_path, file_type=file_type)

    assert df_output.count() == df_sample_data.count()
    assert df_output.exceptAll(df_sample_data)
    assert df_output.exceptAll(df_sample_data)

    # Test error if file already exists, it should throw exception
    with pytest.raises(AnalysisException):
        spark_util.write_dataframe(df=df_sample_data, dest_path=file_path, write_format=file_type, write_mode=WriteMode.ERROR_IF_EXISTS)

def test_write_dataframe_parquet_with_custom_partions(spark_session, df_sample_data, tmp_path):
    """
    Tests writing dataframe as parquet. It also reads back the saved parquet file using the read_dataframe function
    and verify the results. So this test actually tests the write_dataframe and read_dataframe for parquet format
    at the same time.
    """
    file_type = DataFormat.PARQUET
    file_path = f'{tmp_path}/test_write_dataframe_output.parquet'

    spark_util.write_dataframe(df=df_sample_data, dest_path=file_path, write_format=file_type, partitions=2)

    df_output = spark_util.read_dataframe(spark=spark_session, source_path=file_path, file_type=file_type)

    assert df_output.count() == df_sample_data.count()
    assert df_output.exceptAll(df_sample_data)
    assert df_output.exceptAll(df_sample_data)
