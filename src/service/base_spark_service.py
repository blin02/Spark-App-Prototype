from abc import ABCMeta, abstractmethod
from pyspark.sql import SparkSession

from service.base_service import BaseService

class BaseSparkService(BaseService):

    def __init__(self):
        super().__init__()

        #self.spark = SparkSession.builder.getOrCreate()

        self.spark = self.get_spark_session("PySpark Demo App")

    def get_spark_session(self, app_name: str) -> SparkSession:

        spark_session =  SparkSession.builder \
            .appName(app_name) \
            .master("local[*]") \
            .getOrCreate()

        return spark_session
