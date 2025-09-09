import pytest

import os
import shutil
import unittest
from pyspark.sql import SparkSession
from util import spark_util


def test_get_spark_session():
    app_name = "PyTestSparkApp"
    spark_session = spark_util.get_spark_session(app_name)

    assert isinstance(spark_session, SparkSession)
    assert spark_session.conf.get("spark.app.name") == app_name
    assert spark_session.conf.get("spark.master") == "local[*]"


# class TestSparkUtil(unittest. TestCase):
#
#     def setUp(self):
#         self.spark = SparkSession.builder.appName("spark_util").getOrCreate()
#
#         self.write_output_dest_path_parquet = 'tests/resources/spark_util/etl_parquet_output'
#         self.write_output_dest_path_csv = 'tests/resources/spark_ut1l/etl_csv_output'
#
#         self.spark_util = spark_util
#
#
#     def test_read_dataframe_csv(self):
#         file_type = 'csv'
#         df_path = 'tests/resources/enigma_business/outputs/etl.csv'
#
#         read_options = {"header": 'True', "multiLine": 'True'}
#         expected_df = self.spark.read.options(**read_options).format(file_type).load(df_path)
#
#         actual_df = self.spark_util.read_dataframe(spark=self.spark, source_path=df_path, file_type=file_type)
#
#         self.assertEquals(expected_df.exceptAll(actual_df).count(), 0)
#
#     def test_read_dataframe_parquet(self):
#         file_type = 'parquet'
#         df_path = 'tests/resources/enigma_business/inputs/raw.parquet'
#
#         expected_df = self.spark.read.format(file_type).load(df_path)
#
#         actual_df = self.spark_util.read_dataframe(spark=self.spark, source_path=df_path, file_type=file_type)
#
#         self.assertEquals(expected_df.exceptAll(actual_df).count(), 0)
#
#
#     def test_read_dataframe_error(self):
#         file_type ='random_file_type'
#         df_path = 'tests/resources/enigma_business/outputs/etl.csv'
#
#         with self.assertRaises(Exception) as context:
#             self.spark_util.read_dataframe(spark=self.spark, source_path=df_path, file_type=file_type)
#
#         self.assertTrue("File format not supported at this time!" in str(context.exception))
#
#
#     def test_write_dataframe_parquet(self):
#         file_type = 'parquet'
#         df_path = 'tests/resources/enigma_business/outputs/etl.parquet'
#
#         df_to_write = self.spark.read.format(file_type).load(df_path)
#         self.spark_util.write_dataframe(df=df_to_write, dest_path=self.write_output_dest_path_parquet, write_format=file_type, partitions=1)
#         output_df = self.spark.read.parquet(self.write_output_dest_path_parquet)
#
#         self.assertEquals(df_to_write.exceptAll(output_df).count(), 0)
#         shutil.rmtree(self.write_output_dest_path_parquet)
#
#
#     def test_write_dataframe_csv(self):
#         file_type = 'csv'
#         df_path = 'tests/resources/enigma_business/outputs/etl.parquet'
#
#         df_to_write = self.spark.read.format('parquet').load(df_path)
#         self.spark_util.write_dataframe(df=df_to_write, dest_path=self.write_output_dest_path_csv, write_format=file_type, partitions=1, write_options={"header": "True"})
#
#         output_df = self.spark.read.csv(self.write_output_dest_path_csv, header=True, schema=df_to_write.schema)
#
#         self.assertEquals(df_to_write.exceptAll(output_df).count(), 0)
#
#         shutil.rmtree(self.write_output_dest_path_csv)