from pathlib import Path
import pytest

from constant.pipeline import DONATION_RAW_FILE_NAME, DONATION_CLEAN_FILE_NAME
from constant.service_mapper import DATASOURCE_DONATION_1
from constant.spark_constants import DataFormat
from process import transformation_process
from service.ingest_donation1_service import IngestDonation1Service
from util import spark_util


@pytest.fixture (scope="module")
def source_data_path(resource_dir):
    return f"{resource_dir}/donations_raw.parquet"

def test_transform_process_valid_data(source_data_path: str, tmp_path: Path, mocker):
    """

    """
    mock_container = mocker.patch("process.transformation_process.Container")
    mock_transform_service = mocker.MagicMock()

    mock_container_instance = mock_container.return_value
    mock_container_instance.transform_service.return_value = mock_transform_service

    file_type = DataFormat.PARQUET.value
    output_dir_path = str(tmp_path)

    transformation_process.transform(source_data_path, file_type, output_dir_path)

    mock_container.assert_called_once()
    mock_container_instance.transform_service.assert_called_once()

    mock_transform_service.transform.assert_called_once_with(
        source_data_path,
        DataFormat.PARQUET,
        f"{output_dir_path}/{DONATION_CLEAN_FILE_NAME}"
    )


def test_main_valid_data(source_data_path, tmp_path, mocker):
    output_dir_path = str(tmp_path)
    file_type = DataFormat.PARQUET.value
    app_config_path = None

    simulated_args = ["--source_data_path", source_data_path,
                      "--output_dir_path", output_dir_path,
                      "--input_file_type", file_type,
                      "--app_config_path", None
                      ]

    mock_transform = mocker.patch("process.transformation_process.transform")

    transformation_process.main(simulated_args)

    mock_transform.assert_called_once()

    mock_transform.assert_called_once_with(
        source_data_path,
        file_type,
        output_dir_path,
        app_config_path
    )