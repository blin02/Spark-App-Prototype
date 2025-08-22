from config.schema import donation_expectation_suite
from constant.spark_constants import DataFormat
from service.ingest_base_service import IngestBaseService
from service.validate_service import ValidateService
#import util.spark_util
from util import spark_util, gx_util
import great_expectations as gx
from great_expectations.core.expectation_suite import ExpectationSuite
#from great_expectations.checkpoint import SimpleCheckpoint

class IngestDonationService(IngestBaseService):

    def __init__(self):
        super().__init__()
        self.dataset_name = "donation1"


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

        vs = ValidateService()

        vs.validate(df_donation, self.dataset_name)

        # Save data to output path
        #spark_util.write_dataframe(df_donation, output_path, DataFormat.PARQUET)
