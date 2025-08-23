from abc import ABCMeta, abstractmethod, ABC
from pyspark.sql import DataFrame
from constant.spark_constants import DataFormat
from service.base_service import BaseService


class ValidateBaseService(BaseService):
    """
    Base class that all validation service classes should inherit from.
    """

    def __init__(self):
        super().__init__()

    @abstractmethod
    def validate(self, df: DataFrame, dataset_name: str):
        raise NotImplementedError
