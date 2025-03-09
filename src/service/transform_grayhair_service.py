from pyspark.sql.functions import col, lit
from pyspark.sql.functions import to_timestamp
from pyspark.sql.types import StringType
from pyspark.sql.functions import udf
import datetime


from service.transform_service import TransformService
from constant.transformation_constants import RULE_DESCRIPTION_MAPPING


class TransformGrayhairRaw(TransformService):

    def __init__(self):
        super().__init__()


    def translate(self, mapping):
        """
        This function maps values of one column to new column in dataframe.
        @param mapping: Dictionary with values mapping to new column
        @return:
        """
        def translate_(col):
            return mapping.get(col)

        return udf(translate_, StringType())

    def transform_dataframe(self, df, delivery_date, timestamp):
        """
        This function performs any necessary transformation for specific data source,
        @param df: Dataframe object of the data source
        @param kwargs: dynamic named arguments (keyworded varaibles). Can be passed in a dictionary.
        @return:
        """

        delivery_date_dt = self._parse_date_str(delivery_date)
        delivery_date = delivery_date_dt.strftime("%Y%m%d")

        timestamp_dt = self._parse_date_str(timestamp)
        timestamp =  timestamp_dt.strftime("%Y%m%d")


        grayhair_df = df.select(col("identifier").cast("string"), col("_c9").cast("string")) \
            .withColumnRenamed("identifier", "src_id") \
            .withColumnRenamed("_c9", "rule_id") \
            .withColumn("rule_description", self.translate(RULE_DESCRIPTION_MAPPING) ("rule_id")) \
            .withColumn("delivery_date", lit(delivery_date)) \
            .withColumn ("timestamp", lit(timestamp))


        return grayhair_df
