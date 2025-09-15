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

    "validation_config": "../great_expectations"
}


logging_config = {
    "version": 1,
    "disable_existing_loggers": "false",

    # "handlers": {
    #     "console": {
    #         "class": "logging.StreamHandler",
    #         "formatter": "simple",
    #         "stream": "ext://sys.stdout"
    #     }
    # },

    "root": {
        "level": "INFO"
        # "handlers": ["console"]
    }
}