from abc import ABCMeta, abstractmethod
from pyspark.sql import SparkSession

class BaseService:
    __metaclass__ = ABCMeta

    def __init__(self):
        pass

class BaseSparkService(BaseService):

    def __init__(self):
        super().__init__()

        #self.spark = SparkSession.builder.getOrCreate()

        self.spark = SparkSession.builder \
            .appName("PySpark Simple App") \
            .master("local[*]") \
            .getOrCreate()

