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


        for col in df.columns:
            df = df.withColumnRenamed(col, col.replace("__", "_"))

        df.createOrReplaceTempView("enigma_biz_raw")
        df_enigma_biz_snowflake = self.spark.sql('''
        SELECT
            enigma_id,
            company_name,
            primary_street_address_1
            primary_street_address_2"
            primary_city,
            primary_state,
            primary_zip,
            infogroup_id,
            address_0,
            address_1,
            address_2,
            address_3,
            address_4.
            associated_person_0,
            associated_person_1,
            associated_person_2,
            associated_person_3,
            associated_person_4,
            phone_number_0.
            phone_number_1.
            phone_number_2,
            phone_number_3,
            phonenumber_4.
            corporate_structure,
            registrations_0_state,
            registrations_0_issue_date,
            registrations_0_file_number,
            year_incorporated,
            CAST(industry_beta_0_predicted_naics_code AS INT) AS industry_beta_0_predicted_naics_code,
            CAST(business_bankruptcy_bankruptcy_flag AS Boolean) AS business_bankruptcy_bankruptcy_flag,
            CAST(warn_act_notifications_0_percentage_impacted AS FLOAT) AS warn,
            operating_status_last_updated
            FROM enigma_biz_raw        
        ''')

        df_enigma_biz_snowflake = df_enigma_biz_snowflake.withColumn("delivery_date", to_timestamp(lit(delivery_date + " 12:00:00"), 'yyyy-MM-dd HH:mm:ss'))

        return df_enigma_biz_snowflake

