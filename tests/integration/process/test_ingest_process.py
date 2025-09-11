import pytest
from pyspark.errors.exceptions.captured import AnalysisException
from pyspark.sql.types import DoubleType
from constant.common_constants import DEFAULT_ENV, APPLICATION_NAME
from constant.pipeline import DONATION_RAW_FILE_NAME
from constant.service_mapper import DATASOURCE_DONATION_1
from constant.spark_constants import DataFormat
from process import ingest_process
from util import spark_util


@pytest.fixture (scope="module")
def source_data_path(resource_dir):
    return f"{resource_dir}/donations_1.json"

def test_ingest_process_valid_data(source_data_path, tmp_path):
    """
    Test the ingest_process function. Doing simple check here because it is integration test,
    it supposedly goes through the whole process including data validation successfully if there was no exception.
    Assume unit testing for all it's dependent functions have been done.
    """

    file_type = DataFormat.JSON.value
    data_source = DATASOURCE_DONATION_1
    env = DEFAULT_ENV
    ingest_process.ingestion_process(source_data_path, file_type, tmp_path, data_source, env)

    result_path = f"{tmp_path}/{DONATION_RAW_FILE_NAME}"
    df = spark_util.read_dataframe(spark_util.get_spark_session(APPLICATION_NAME), result_path, DataFormat.PARQUET)

    assert df.count() == 6
    assert isinstance(df.schema["amount"].dataType, DoubleType)

def test_main_valid_data(source_data_path, tmp_path):
    output_dir_path = str(tmp_path)
    file_type = DataFormat.JSON.value
    data_source = DATASOURCE_DONATION_1
    env = DEFAULT_ENV

    simulated_args = ["--source_data_path", source_data_path,
                      "--output_dir_path", output_dir_path,
                      "--file_type", file_type,
                      "--data_source", data_source,
                      "--env", env]

    ingest_process.main(simulated_args)

def test_main_missing_column(resource_dir, tmp_path):
    source_data_path = f"{resource_dir}/donations_1_missing_column.json"
    output_dir_path = str(tmp_path)
    file_type = DataFormat.JSON.value
    data_source = DATASOURCE_DONATION_1
    env = DEFAULT_ENV

    simulated_args = ["--source_data_path", source_data_path,
                      "--output_dir_path", output_dir_path,
                      "--file_type", file_type,
                      "--data_source", data_source,
                      "--env", env]

    with pytest.raises(AnalysisException):
        ingest_process.main(simulated_args)