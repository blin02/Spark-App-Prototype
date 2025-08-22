donation_expectation_suite = {
    "name": "donation_expectation_suite",
    "expectations": [
        {
            "type": "expect_table_columns_to_match_ordered_list",
            "kwargs": {"column_list": ["donor_id", "campaign_id", "amount", "timestamp"]},
        },
        # ********************** Specify Not Null columns **********************
        {
            "type": "expect_column_values_to_not_be_null",
            "kwargs": {"column": "user_id"},
        },
        {
            "type": "expect_column_values_to_not_be_null",
            "kwargs": {"column": "campaign_id"},
        },
        {
            "type": "expect_column_values_to_not_be_null",
            "kwargs": {"column": "amount"},
        },
        {
            "type": "expect_column_values_to_not_be_null",
            "kwargs": {"column": "timestamp"},
        },
        # ********************** Define data types **********************
        {
            "type": "expect_column_values_to_be_of_type",
            "kwargs": {
                "column": "donor_id",
                "type_": "string"
            },
            "meta": {}
        },
        {
            "type": "expect_column_values_to_be_of_type",
            "kwargs": {
                "column": "campaign_id",
                "type_": "string"
            },
            "meta": {}
        },
        {
            "type": "expect_column_values_to_be_of_type",
            "kwargs": {
                "column": "amount",
                "type_": "double"
            },
            "meta": {}
        },
        {
            "type": "expect_column_values_to_be_of_type",
            "kwargs": {
                "column": "amount",
                "type_": "double"
            },
            "meta": {}
        }
    ],
}