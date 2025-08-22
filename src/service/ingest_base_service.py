from abc import abstractmethod
from constant.spark_constants import DataFormat
from service.base_spark_service import BaseSparkService
from service.validate_base_service import ValidateBaseService

class IngestBaseService(BaseSparkService):

    def __init__(self, validation_service: ValidateBaseService):
        super().__init__()
        self.validation_service = validation_service

    @abstractmethod
    def ingest_data(self, input_path: str, input_file_type: DataFormat, output_path: str):
        raise NotImplementedError
