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
    def validate(self, df: DataFrame, **kwargs):
        """
        Validates the schema and value of the data in the DataFrame object.
        :param df: the DataFrame object that contains the data to be validated
        :param kwargs: dynamic named arguments (keyworded variables). Can be passed in a dictionary
        :return:
        """
        raise NotImplementedError
