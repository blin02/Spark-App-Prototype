from constant.spark_constants import DataFormat
from service.ingest_base_service import IngestBaseService
from service.validate_base_service import ValidateBaseService
from service.validate_service_gx import ValidateService
from util import spark_util

class IngestDonation1Service(IngestBaseService):
    """
    Class that ingest donation data from vendor 1.
    """

    def __init__(self, validation_service: ValidateBaseService):
        super().__init__(validation_service)
        self.dataset_name = "donation1_raw"


    def ingest_data(self, input_path: str, input_file_type: DataFormat, output_path: str):
        """
        Read source data into DataFrame then store to the specified output path. Data will be validated before writing.

        :param input_path: input path for the source data
        :param input_file_type: input file type or data format
        :param output_path: output path stores the validated source data
        :return:
        """

        read_options = None

        # Assume we know that for this project, json data is enclosed by []
        if input_file_type == DataFormat.JSON:
            read_options = {"multiLine": "true"}

        # Load data from input path into DataFrame
        df = spark_util.read_dataframe(self.spark, input_path, input_file_type, read_options)
        df.createOrReplaceTempView("donation_raw")

        df_donation = self.spark.sql('''
        SELECT
            donor_id,
            campaign_id,
            CAST(amount AS DOUBLE) AS amount,
            timestamp
        FROM donation_raw        
        ''')

        self.validation_service.validate(df_donation, self.dataset_name)

        # Save data to output path
        spark_util.write_dataframe(df_donation, output_path, DataFormat.PARQUET)
