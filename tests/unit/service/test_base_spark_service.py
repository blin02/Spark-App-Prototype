import pytest
from service.base_spark_service import BaseSparkService


@pytest.fixture (scope="module")
def base_spark_service():
    yield BaseSparkService()
