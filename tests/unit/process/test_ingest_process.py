from pathlib import Path
import pytest

from constant.pipeline import DONATION_RAW_FILE_NAME
from constant.service_mapper import DATASOURCE_DONATION_1
from constant.spark_constants import DataFormat
from process import ingest_process
from service.ingest_donation1_service import IngestDonation1Service
from util import spark_util


@pytest.fixture (scope="module")
def source_data_path(resource_dir):
    return f"{resource_dir}/donations_1.json"

def test_ingest_process_valid_data(source_data_path: str, tmp_path: Path, mocker):
    """

    """
    mock_container = mocker.patch("process.ingest_process.Container")
    mock_ingest_service = mocker.MagicMock()

    mock_container_instance = mock_container.return_value
    mock_container_instance.ingest_service.return_value = mock_ingest_service

    file_type = DataFormat.JSON.value
    data_source = DATASOURCE_DONATION_1
    output_dir_path = str(tmp_path)

    ingest_process.ingest(source_data_path, file_type, output_dir_path, data_source)

    mock_container.assert_called_once()

    mock_ingest_service.ingest_data.assert_called_once_with(
        source_data_path,
        DataFormat.JSON,
        f"{output_dir_path}/{DONATION_RAW_FILE_NAME}"
    )

def test_main_valid_data(source_data_path, tmp_path, mocker):
    output_dir_path = str(tmp_path)
    file_type = DataFormat.PARQUET.value
    app_config_path = None

    simulated_args = ["--source_data_path", source_data_path,
                      "--output_dir_path", output_dir_path,
                      "--file_type", file_type,
                      "--data_source", DATASOURCE_DONATION_1,
                      "--app_config_path", app_config_path
                      ]

    mock_ingest = mocker.patch("process.ingest_process.ingest")

    ingest_process.main(simulated_args)

    mock_ingest.assert_called_once()

    mock_ingest.assert_called_once_with(
        source_data_path,
        file_type,
        output_dir_path,
        DATASOURCE_DONATION_1,
        app_config_path
    )