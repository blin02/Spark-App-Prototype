from abc import abstractmethod

from constant.spark_constants import DataFormat
from service.base_service import BaseSparkService

class IngestBaseService(BaseSparkService):

    def __init__(self):
        super().__init__()

    # @abstractmethod
    # def validate(self, df: DataFrame):
    #     raise NotImplementedError

    @abstractmethod
    def ingest_data(self, input_path: str, input_file_type: DataFormat, output_path: str):
        raise NotImplementedError


    # def load_file_to_dataframe(self, path: str, file_format: DataFormat) -> DataFrame:
    #     df = None
    #
    #     if file_format == DataFormat.JSON:
    #         df = pd.read_json(path)
    #     elif file_format == DataFormat.CSV:
    #         df = pd.read_csv(path, header=0)
    #     elif file_format == DataFormat.PARQUET:
    #         df = pd.read_parquet(path)
    #     else:
    #         print("Unsupported format")
    #
    #     return df
    #
    # def save_as_parquet(self, df: DataFrame, path: str, write_mode: WriteMode = None, partition_cols: List[str] = None):
    #
    #     df.to_parquet(path, partition_cols = partition_cols)