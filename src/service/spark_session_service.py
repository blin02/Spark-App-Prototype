from pyspark.sql import SparkSession

from service.base_service import BaseService
from util import spark_util


class SparkSessionService(BaseService):

    def __init__(self, secret_service: SecretService, key_app_client_id, key_app_client_secret, api_url, api_env):

        super().__init__()
        self.api_url = ""
        self.api_env = ""

    def get_spark_session(self, app_name, is_onelake=False, hadoop_version="2.8"):


        if is_onelake:
            client_id = ""
            client_secret = ""

            spark_session = spark_util.get_onelake_spark_session(app_name, client_id, client_secret, self.api_url, self.api_env, hadoop_version)

        else:
            if app_name:
                spark_session = SparkSession.builder.appName(app_name).getOrCreate()
            else:
                spark_session = SparkSession.builder.getOrCreate()