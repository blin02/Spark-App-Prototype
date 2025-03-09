rom pyspark. sql functions import col, lit
rom pyspark. sql. functions import to_ timestamp
rom Pyspark. sql. types import StringType
rom pyspark.sql.functions import udf
mport datetime


'rom apollo_common.service.transform_service import TransformService
rom apollo_common.constant.transformation_constants import RULE_DESCRIPTION_MAPPING


class


TransfornGrayhairaw(TransformService).


def __init_(self):
super().__init ()


def translate(self, mapping):
This function maps values of one column to new column in dateframe.
@param mapping: Dictionary with values mapping to new column
@return:
def translate_(col):
return mapping.get(col)
return udf(translate_, StringType())
def transform_dataframe(self, df, delivery_date, timestamp):
This function performs any necessary transformation for specific data source,
@param df: Dataframe object of the data source
@param kwargs: dynamic named arguments (keyworded varaibles). Can be passed in a dictionary.
dreturn:
delivery_date_dt = self._parse_date_str(delivery_date)
delivery_date = delivery_date_dt.strftime("sY3msd")


timestamp_dt = self._parse_date_str(timestamp)
timestamp
timestamp_dt.strftime("8Y8m%d')


grayhair_df = df.select(col("identifier").cast("string"), col("_c9").cast("string")) \
.withColumnRenamed("identifier", "src_id") \
withColumnRenamed("_c9", "rule_id") \
.withColumn("rule_description", self.translate(RULE_DESCRIPTION_MAPPING) ("rule_id")) \
.withColumn("delivery_date", lit(delivery_date)) \
.withColumn ("times: tamp'
lit (timest tamp) )


return grayhair_df
