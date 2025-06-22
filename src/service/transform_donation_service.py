from pyspark.sql.functions import col, lit
from pyspark.sql.functions import to_timestamp
import datetime


from service.transform_service import TransformService

class TransformEnigmaBizRaw(TransformService):

    def __init__(self):
        super().__init__()


    def transform_dataframe(self, df, delivery_date):
        """
        This function performs transformation for Enigma business data.
        @param df: Dataframe object of the data source
        @param delivery_date: Date in string type, must be one of these date formats: YYYYMMDD or YYYY-MM-DD
        @return: Dataframe object of the transformed data
        """

        delivery_date_dt = self._parse_date_str(delivery_date)
        delivery_date = delivery_date_dt.strftime('%Y-%m-%d')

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

        return df_donation

