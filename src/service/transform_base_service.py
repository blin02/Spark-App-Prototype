from abc import abstractmethod
from constant.spark_constants import DataFormat
from service.base_spark_service import BaseSparkService
from service.validate_base_service import ValidateBaseService
from pyspark.sql import DataFrame

class TransformBaseService(BaseSparkService):
    """
    Base class that all transform service classes should inherit from.

    Provides common functionality for schema validation and logging.
    """

    def __init__(self, validation_service: ValidateBaseService):
        super().__init__()
        self.validation_service = validation_service

    @abstractmethod
    def transform(self, input_path: str, input_file_type: DataFormat, output_path: str) -> DataFrame:
        raise NotImplementedError
