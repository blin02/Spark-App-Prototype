import argparse
import sys

from constant.pipeline import DONATION_RAW_FILE_NAME, DATASOURCE_DONATION
from container.main_container import Container
from constant.spark_constants import WriteMode, DataFormat, READ_FORMATS
import logging
from config import logging_setup

logging_setup.setup()
logger = logging.getLogger(__name__)

def ingest(source_data_path: str, file_type: str, output_dir_path: str, data_source: str, app_config_path: str = None):
    logger.info("******* Process starts ******")

    file_type_enum = DataFormat(DataFormat[file_type.upper()])

    container = Container(app_config_path)

    container.config.data_source.from_value(data_source)

    ingest_service = container.ingest_service()

    output_path = f"{output_dir_path}/{DONATION_RAW_FILE_NAME}"

    logger.info(output_path)

    ingest_service.ingest_data(source_data_path, file_type_enum, output_path)

    logger.info("******** Process Ends ******")

def main(argv=None):
    # If argv is None, use the actual command-line arguments
    if argv is None:
        argv = sys.argv[1:]

    # Setup expected argument parameters
    arg_parser = argparse.ArgumentParser(description="")
    arg_parser.add_argument('--source_data_path', required=True, metavar='<source_data_path>')
    arg_parser.add_argument('--output_dir_path', required=True, metavar='<output_dir_path>')
    arg_parser.add_argument('--file_type', required=True, metavar= '<file_type>', choices=READ_FORMATS)
    arg_parser.add_argument ('--data_source', required=True, metavar='<data_source>', choices=DATASOURCE_DONATION)
    arg_parser.add_argument('--app_config_path', required=False, default=None, metavar='<app_config_path>')

    # Parse expected argument parameters
    args, unknown = arg_parser.parse_known_args(argv)

    ingest(args.source_data_path, args.file_type, args.output_dir_path, args.data_source, args.app_config_path)

if __name__ == "__main__":
    main()