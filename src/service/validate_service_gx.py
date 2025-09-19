from great_expectations import ResultFormat
from great_expectations.core import ExpectationValidationResult, ExpectationSuiteValidationResult
from service.validate_base_service import ValidateBaseService, ValidationException
import great_expectations as gx
from pyspark.sql import DataFrame

SPARK_DATASOURCE_NAME = "spark_runtime"
BATCH_DEFINITION_NAME = "whole_df"

class ValidateServiceGX(ValidateBaseService):
    """
    Class that handles validation using Great Expectations.
    """

    def __init__(self, context_root_dir: str = None):
        super().__init__()
        self.context_root_dir = context_root_dir

    def validate(self, df: DataFrame, dataset_name: str):
        """
        Validates the schema and value of the data in the DataFrame object.
        :param df: the DataFrame object that contains the data to be validated

        :param df:
        :param dataset_name:
        :return:
        """

        # Load your manual config, it will look for the name "great_expectations"
        if self.context_root_dir:
            context = gx.get_context(context_root_dir = self.context_root_dir)
        else:
            context = gx.get_context()

        ds = context.data_sources.get(SPARK_DATASOURCE_NAME)

        asset = ds.get_asset(name = dataset_name)

        bd = asset.get_batch_definition(BATCH_DEFINITION_NAME)

        # Direct validation
        batch = bd.get_batch(batch_parameters={"dataframe": df})

        suite = context.suites.get(f"{dataset_name}_suite")

        validation = batch.validate(expect = suite, result_format =  ResultFormat.BASIC)

        self.logger.info(f"Validation Success: {validation.success}")

        if not validation.success:
            self.show_validation_results(validation)
            raise ValidationException("Data validation check failed")

    def show_validation_results(self, validation: ExpectationSuiteValidationResult):
        # Loop through each expectation result
        for res in validation.results:
            if not res.success:
                cfg = res.expectation_config  # the expectation definition
                self.logger.error(f"Expectation: {cfg.type} {cfg.kwargs}")
                #self.logger.error(f"  -> Success: {res.success}")