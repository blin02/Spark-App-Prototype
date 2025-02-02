import os
from logging import Logger

import yaml
import logging.config
from config import default
from constant.common_constants import APPLICATION_NAME


def setup(config_path = None):
    """
    Loads logging configuration from a file based config path.
    """

    # if config_path is not set, try to read from environment variables
    if config_path is None:
        config_path = os.getenv(f"{APPLICATION_NAME}_Logging")

    if config_path:
        with open(config_path, "rt") as f:
            config_dict = yaml.safe_load(f.read())

        logging.info(f"Logging configured from {config_path}")
    else:
        config_dict = default.logging_config

    logging.config.dictConfig(config_dict)
