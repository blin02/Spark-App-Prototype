import pytest
from service.validate_base_service import ValidationException
from util import spark_util


def test_valid_data(validation_service, tmp_path, mocker):
    """
    Test case for valid donation data
    """

    # Sample valid data
    schema = ["donor_id", "campaign_id", "amount", "timestamp"]
    data = [
        ("d1", "campaign_1", 100.0, "2024-01-01T12:00:00"),
        ("d2", "campaign_2", 300.0, "2024-01-02T10:30:00")
    ]
    df = validation_service.spark.createDataFrame(data, schema)

    validation_service.validate(df, "donation1_raw")

def test_ingest_missing_column_donation_data(validation_service, tmp_path, mocker):
    """
    Test case for validating donation data with missing columns
    """

    # Sample valid data
    schema = ["donor_id", "campaign_id", "amount"]
    data = [
        ("d1", "campaign_1", 100.0),
        ("d2", "campaign_1", 300.0)
    ]
    df = validation_service.spark.createDataFrame(data, schema)

    with pytest.raises(ValidationException):
        validation_service.validate(df, "donation1_raw")