from pathlib import Path

app_config = {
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
    "validation_config": f"{Path(__file__).parent.parent.absolute()}/great_expectations"
}


logging_config = {
    "version": 1,
    "disable_existing_loggers": False,

    "handlers": {
        "console": {
            "class": "logging.StreamHandler"
        }
    },

    "root": {
        "level": "DEBUG"
    }
}