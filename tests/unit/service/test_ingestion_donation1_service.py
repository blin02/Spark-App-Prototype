import shutil
import pytest
from pathlib import Path
from constant.spark_constants import DataFormat
from service.ingest_donation1_service import IngestDonation1Service
from service.validate_service_gx import ValidateServiceGX
from util import spark_util

@pytest.fixture(scope="module")
def validation_service():
    yield ValidateServiceGX("src/great_expectations")

@pytest.fixture(scope="module")
def ingestion_service(validation_service):

    # The 'yield' keyword is used to pass the object to the test.
    # Code before 'yield' is the setup part.
    print("\n[SETUP] Creating a new IngestDonationService instance")

    yield IngestDonation1Service(validation_service)

    # Code after 'yield' is the teardown part. It runs after the test is done.
    print("\n[TEARDOWN] Test finished, cleaning up.")

def test_ingest_valid_donation_data(ingestion_service, tmp_path, mocker):
    """
    Test case for valid donation data
    """

    # Sample valid data
    schema = ["donor_id", "campaign_id", "amount", "timestamp"]
    input_data = [
        ("d1", "campaign_1", "100.0", "2024-01-01T12:00:00"),
        ("d2", "campaign_2", "300.0", "2024-01-02T10:30:00")
    ]
    output_data = [
        ("d1", "campaign_1", 100.0, "2024-01-01T12:00:00"),
        ("d2", "campaign_2", 300.0, "2024-01-02T10:30:00")
    ]
    df_input = ingestion_service.spark.createDataFrame(input_data, schema)
    df_expected = ingestion_service.spark.createDataFrame(output_data, schema)

    mock_get_data = mocker.patch("service.ingest_donation1_service.spark_util.read_dataframe")
    mock_get_data.return_value = df_input

    mock_save_data = mocker.patch("service.ingest_donation1_service.spark_util.write_dataframe")

    input_path, input_file_type,  = "", DataFormat.JSON
    output_path =  f"{tmp_path}/donations1_raw.parquet"

    # 2. Spy on the save method to capture its arguments, We are targeting the save method on the DataFrameWriter class.
    spy_on_write = mocker.spy(spark_util, "write_dataframe")

    ingestion_service.ingest_data(input_path, input_file_type, output_path)

    #    First, get the arguments the spy was called with.
    #    call_args[0] is a tuple of positional args. The first one is the DataFrame itself.
    #    call_args[1] is a dict of keyword args.
    call_args = spy_on_write.call_args
    df_output = call_args[0][0]  # This is the DataFrame the function tried to save

    mock_get_data.assert_called_once()
    mock_save_data.assert_called_once()
    assert df_output.count() == 2
    assert df_expected.exceptAll(df_output).count() == 0
    assert df_output.exceptAll(df_expected).count() == 0


def test_ingest_missing_column_donation_data(ingestion_service, tmp_path, mocker):
    """
    Test case for validating donation data with missing columns
    """

    # Sample valid data
    schema_invalid = ["donor_id", "campaign_id", "amount"]
    input_data = [
        ("d1", "campaign_1", "100.0"),
        ("d2", "campaign_1", "300.0")
    ]

    df_input = ingestion_service.spark.createDataFrame(input_data, schema_invalid)

    mock_get_data = mocker.patch("service.ingest_donation1_service.spark_util.read_dataframe")
    mock_get_data.return_value = df_input

    input_path, input_file_type,  = "", DataFormat.JSON
    output_path =  f"{tmp_path}/donations1_raw.parquet"

    with pytest.raises(Exception):
        ingestion_service.ingest_data(input_path, input_file_type, output_path)


def test_ingest_missing_value_donation_data(ingestion_service, tmp_path, mocker):
    """
    Test case for validating donation data with missing values
    """

    # Sample valid data
    schema_invalid = ["donor_id", "campaign_id", "amount", "timestamp"]
    input_data = [
        ("d1", "campaign_1", "100.0", "100.0"),
        ("d2", "campaign_1", None, "300.0")
    ]

    df_input = ingestion_service.spark.createDataFrame(input_data, schema_invalid)

    mock_get_data = mocker.patch("service.ingest_donation1_service.spark_util.read_dataframe")
    mock_get_data.return_value = df_input

    input_path, input_file_type,  = "", DataFormat.JSON
    output_path =  f"{tmp_path}/donations1_raw.parquet"

    with pytest.raises(Exception):
        ingestion_service.ingest_data(input_path, input_file_type, output_path)
