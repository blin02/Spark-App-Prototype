import great_expectations as gx
from great_expectations.core.batch import RuntimeBatchRequest
from great_expectations.core.expectation_suite import ExpectationSuite
from pyspark.sql import DataFrame
from great_expectations.validator.validator import Validator

def get_validator(suite_dict: dict[str, str], df: DataFrame, df_asset_name: str) -> Validator:
    """

    :param suite: The suite (dictionary object) that contains the validation rules for a dataframe
    :param df: The dataframe that needs to be validated
    :param df_asset_name: The name of the DataFrame asset. This can be any arbitrary string
    :return: a Validator (great_expectations.validator.validator.Validator) with a batch list and an ExpectationSuite
    """
    # Get GX Context and Load the Suite from the Dictionary
    context = gx.get_context()

    datasource_name = "spark_datasource"

    spark_ds = context.data_sources.add_spark("spark_ds")

    # Add a Spark datasource that can accept runtime dataframes
    spark_ds = context.data_sources.add_or_update_spark(name="spark_runtime_ds")

    # Create a DataFrame asset and build a batch request from the live df
    asset = spark_ds.add_dataframe_asset(name="in_memory_asset")

    batch_request = asset.build_batch_request(options = {"dataframe": df})

    return validator