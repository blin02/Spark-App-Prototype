from constant.common_constants import APPLICATION_NAME
from service.base_service import BaseService
from util import spark_util


class BaseSparkService(BaseService):
    """
    Base class for Spark service classes.

    All service classes that use Spark should inherit from this class
    to ensure a consistent structure and shared functionality.
    """

    def __init__(self):
        super().__init__()
        self.spark = spark_util.get_spark_session(APPLICATION_NAME)


