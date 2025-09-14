from pathlib import Path

config = {
    "env": "local",
    "secret_management": {
        "chamber_id": "",
        "vault_role": "",
        "key_of_spark_app_client_id": "",
        "key_of_spark_app_client_secret": ""
    },
    "aws": {
        "region": "west"
    },

    "validation_config": "../great_expectations"
}