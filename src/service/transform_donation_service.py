from pyspark.sql.functions import to_date, col
from pyspark.sql import DataFrame
from constant.spark_constants import DataFormat
from service.transform_base_service import TransformBaseService
from service.validate_base_service import ValidateBaseService
from util import spark_util

class TransformDonataionService(TransformBaseService):
    """
    Class that transform the raw data into a cleaner state, plus any simple aggregations.
    """

    def __init__(self, validation_service: ValidateBaseService):
        super().__init__(validation_service)
        self.dataset_name = "donation_transformed"

#    def ingest_data(self, input_path: str, input_file_type: DataFormat, output_path: str):

    def transform(self, input_path: str, input_file_type: DataFormat, output_path: str) -> DataFrame:
        """
        This function performs transformation for Enigma business data.
        @param df: Dataframe object of the data source
        @param delivery_date: Date in string type, must be one of these date formats: YYYYMMDD or YYYY-MM-DD
        @return: Dataframe object of the transformed data
        """

        read_options = None

        # Assume we know that for this project, json data is enclosed by []
        if input_file_type == DataFormat.JSON:
            read_options = {"multiLine": "true"}

        # Load data from input path into DataFrame
        df = spark_util.read_dataframe(self.spark, input_path, input_file_type, read_options)

        df_transformed = df.withColumn("donation_date", to_date(col("timestamp")))

        is_valid = self.validation_service.validate(df_transformed, self.dataset_name)

        if is_valid:
            spark_util.write_dataframe(df_transformed, output_path, DataFormat.PARQUET)

        return df_transformed

    def get_donation_per_day(self, df: DataFrame, output_path: str) -> DataFrame :

        # 3. Group by the date column and sum the 'amount'
        # Method A.1: Group by the new 'transaction_day' column
        df_result = df.groupBy("donation_date").sum()

        spark_util.write_dataframe(df_result, output_path, DataFormat.PARQUET)

        return df_result