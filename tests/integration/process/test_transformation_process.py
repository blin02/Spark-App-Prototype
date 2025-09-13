import pytest
from constant.common_constants import DEFAULT_ENV, APPLICATION_NAME
from constant.spark_constants import DataFormat
from process import transformation_process


@pytest.fixture (scope="module")
def source_data_path(resource_dir):
    return f"{resource_dir}/donation_raw.parquet"

def test_main_valid_data(source_data_path, tmp_path):
    output_dir_path = str(tmp_path)
    file_type = DataFormat.PARQUET.value
    env = DEFAULT_ENV

    simulated_args = ["--source_data_path", source_data_path,
                      "--output_dir_path", output_dir_path,
                      "--input_file_type", file_type,
                      "--env", env]

    transformation_process.main(simulated_args)

def test_main_valid_data_dev(source_data_path, tmp_path):
    output_dir_path = str(tmp_path)
    file_type = DataFormat.PARQUET.value
    env = "dev"

    simulated_args = ["--source_data_path", source_data_path,
                      "--output_dir_path", output_dir_path,
                      "--input_file_type", file_type,
                      "--env", env]

    transformation_process.main(simulated_args)