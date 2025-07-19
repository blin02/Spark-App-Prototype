from pyspark.sql.functions import col, lit
from pyspark.sql.functions import to_timestamp
import datetime
from pyspark.sql import SparkSession

from service.ingest_base_service import IngestBaseService
#import util.spark_util
from util import spark_util


class IngestDonationService(IngestBaseService):

    def __init__(self):
        super().__init__()

    # def validate(self, df: DataFrame):
    #     spark = SparkSession.builder.appName("PySparkDataFrameExample").getOrCreate()
    #
    #     spark

    def ingest_data(self, input_path: str, output_path: str):
        """

        """

        file_type, read_option = "", {}

        # Load data from input path into DataFrame

        df = spark_util.read_dataframe(self.spark, input_path, output_path, file_type, read_option)


        # Validate Data


        df.createOrReplaceTempView("donation_raw")

        df_donation = self.spark.sql('''
        SELECT
            donor_id,
            campaign_id,
            CAST(amount AS FLOAT) AS amount
            timestamp
        FROM donation_raw        
        ''')

        #df_donation = df_donation.withColumn("delivery_date", to_timestamp(lit(delivery_date + " 12:00:00"), 'yyyy-MM-dd HH:mm:ss'))


        # Save data to output path

