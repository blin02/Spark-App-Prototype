from pyspark.sql import SparkSession
import pytest
from service.base_spark_service import BaseSparkService


@pytest.fixture (scope="module")
def base_spark_service():
    yield BaseSparkService()

# def test_get_spark_session(base_spark_service):
#     app_name = "PyTestSparkApp"
#     spark_session = base_spark_service.get_spark_session(app_name)
#
#     assert isinstance(spark_session, SparkSession)
#     assert spark_session.conf.get("spark.app.name") == app_name
#     assert spark_session.conf.get("spark.master") == "local[*]"