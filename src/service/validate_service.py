#from config.schema import donation_expectation_suite
from great_expectations import ResultFormat

from constant.spark_constants import DataFormat
from service.ingest_base_service import IngestBaseService
from service.validate_base_service import ValidateBaseService
#import util.spark_util
from util import spark_util, gx_util
import great_expectations as gx
from great_expectations.core.expectation_suite import ExpectationSuite
#from great_expectations.checkpoint import SimpleCheckpoint
from pyspark.sql import DataFrame

class ValidateService(ValidateBaseService):

    def __init__(self):
        super().__init__()


    def validate(self, df: DataFrame) -> bool:
        # Load your manual config
        context = gx.get_context(context_root_dir="../great_expectations")

        ds = context.data_sources.get("spark_runtime")

        asset = ds.get_asset(name="donation1")

        bd = asset.get_batch_definition("whole_df")

        # Direct validation
        batch = bd.get_batch(batch_parameters={"dataframe": df})

        suite = context.suites.get("donation_expectation_suite")

        validation = batch.validate(expect = suite, result_format =  ResultFormat.BASIC)

        print("success:", validation.success)

        # Loop through each expectation result
        for res in validation.results:
            cfg = res.expectation_config  # the expectation definition
            print(f"Expectation: {cfg.type} {cfg.kwargs}")
            print("  -> Success:", res.success)

        return validation.success