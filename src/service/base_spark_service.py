from pyspark.sql import SparkSession

from constant.common_constants import APPLICATION_NAME
from service.base_service import BaseService

class BaseSparkService(BaseService):
    """
    Base class for Spark service classes.

    All service classes that use Spark should inherit from this class
    to ensure a consistent structure and shared functionality.
    """

    def __init__(self):
        super().__init__()
        self.spark = self.get_spark_session(APPLICATION_NAME)

    def get_spark_session(self, app_name: str) -> SparkSession:
        """
        Function that get or create a Spark session.

        :param app_name: Application name
        :return: a SparkSession object
        """

        spark_session =  SparkSession.builder \
            .appName(app_name) \
            .master("local[*]") \
            .getOrCreate()

        return spark_session
