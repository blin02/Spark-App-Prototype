import pytest
from pathlib import Path
from constant.spark_constants import DataFormat
from service.ingest_donation1_service import IngestDonation1Service
from service.validate_service_gx import ValidateServiceGX
from util import spark_util

@pytest.fixture
def validation_service():
    yield ValidateServiceGX()

@pytest.fixture
def ingestion_service(validation_service):

    # The 'yield' keyword is used to pass the object to the test.
    # Code before 'yield' is the setup part.
    print("\n[SETUP] Creating a new IngestDonationService instance")

    yield IngestDonation1Service(validation_service)

    # Code after 'yield' is the teardown part. It runs after the test is done.
    print("\n[TEARDOWN] Test finished, cleaning up.")

def test_ingest_valid_donation_data(ingestion_service, mocker):
    """
    Test case for valid donation data
    """

    schema = ["donor_id", "campaign_id", "amount", "timestamp"]
    #data = [("Alice", 25), ("Bob", 35), ("Charlie", 40)]

    # Sample valid data
    schema = ["donor_id", "campaign_id", "amount", "timestamp"]
    data = [
        ("d1", "campaign_1", 100.0, "2024-01-01T12:00:00"),
        ("d2", "campaign_1", 300.0, "2024-01-02T10:30:00")
    ]
    df = ingestion_service.spark.createDataFrame(data, schema)

    mock_get_data = mocker.patch("service.ingest_donation1_service.spark_util.read_dataframe")
    mock_get_data.return_value = df

    input_path, input_file_type,  = "", DataFormat.JSON

    tests_dir_path = Path(__file__).parent.parent.absolute()
    temp_dir = tests_dir_path / "temp"

    if not temp_dir.is_dir():
        temp_dir.mkdir()
    file_name = "donations1_raw.parquet"

    output_path =  f"{temp_dir}/{file_name}"


    # 2. Spy on the save method to capture its arguments, We are targeting the save method on the DataFrameWriter class.
    spy_on_write = mocker.spy(spark_util.write_dataframe)

    ingestion_service.ingest_data(input_path, input_file_type, output_path)


    # 4. Assert:
    #    First, get the arguments the spy was called with.
    #    call_args[0] is a tuple of positional args. The first one is the DataFrame itself.
    #    call_args[1] is a dict of keyword args.
    call_args = spy_on_write.call_args
    df_output = call_args[0][0]  # This is the DataFrame the function tried to save


    mock_get_data.assert_called_once_with(ingestion_service.spark, input_path, input_file_type)
    assert df_output.count() == 2
    # results = df_output.collect()
    # assert results[0]["donor_id"] == "d1"
    # assert results[1]["donor_id"] == "d2"

