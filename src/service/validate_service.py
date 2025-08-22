#from config.schema import donation_expectation_suite
import os

from great_expectations import ResultFormat
from great_expectations.core import ExpectationValidationResult, ExpectationSuiteValidationResult
from service.validate_base_service import ValidateBaseService
from util import spark_util, gx_util
import great_expectations as gx
from great_expectations.core.expectation_suite import ExpectationSuite
from pyspark.sql import DataFrame

SPARK_DATASOURCE_NAME = "spark_runtime"
BATCH_DEFINITION_NAME = "whole_df"


class ValidateService(ValidateBaseService):

    def __init__(self):
        super().__init__()


    def validate(self, df: DataFrame, dataset_name: str) -> bool:
        # Load your manual config, it will look for the name "great_expectations"
        context = gx.get_context()

        ds = context.data_sources.get(SPARK_DATASOURCE_NAME)

        asset = ds.get_asset(name = dataset_name)

        bd = asset.get_batch_definition(BATCH_DEFINITION_NAME)

        # Direct validation
        batch = bd.get_batch(batch_parameters={"dataframe": df})

        suite = context.suites.get(f"{dataset_name}_suite")

        validation = batch.validate(expect = suite, result_format =  ResultFormat.BASIC)

        self.show_validation_results(validation)

        return validation.success

    def show_validation_results(self, validation: ExpectationSuiteValidationResult):
        print("success:", validation.success)

        # Loop through each expectation result
        for res in validation.results:
            cfg = res.expectation_config  # the expectation definition
            print(f"Expectation: {cfg.type} {cfg.kwargs}")
            print("  -> Success:", res.success)