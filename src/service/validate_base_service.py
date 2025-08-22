from abc import ABCMeta, abstractmethod
from pyspark.sql import DataFrame
from constant.spark_constants import DataFormat
from service.base_service import BaseSparkService, BaseService


class ValidateBaseService(BaseService):

    def __init__(self):
        super().__init__()

    @abstractmethod
    def validate(self, df: DataFrame, dataset_name: str):
        raise NotImplementedError
