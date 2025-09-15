import os
from logging import Logger

import yaml
import logging.config
from config import default

def setup(config_path = None):
    """
    Loads logging configuration from a file based config path.
    """
    # env = os.getenv("APP_ENV", "development")
    # config_path = f"config/logging_{env}.yaml"

    config_dict = default.logging_config

    if config_path:
        with open(config_path, "rt") as f:
            config_dict = yaml.safe_load(f.read())

        logging.info(f"Logging configured from {config_path}")

    logging.config.dictConfig(config_dict)
