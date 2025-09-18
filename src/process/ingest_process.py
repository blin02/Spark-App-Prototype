import argparse
import sys

from constant.pipeline import DONATION_RAW_FILE_NAME
from constant.service_mapper import DONATION_SERVICE_MAPPER
from container.main_container import Container
from service.ingest_base_service import IngestBaseService
from service.ingest_donation1_service import IngestDonation1Service
from constant.spark_constants import WriteMode, DataFormat, READ_FORMATS
import service
import logging
from config import logging_setup

logging_setup.setup()
logger = logging.getLogger(__name__)

def ingestion_process(source_data_path: str, file_type: str, output_dir_path: str, data_source: str, app_config_path: str = None):
    logger.info("******* Process starts ******")

    file_type_enum = DataFormat(DataFormat[file_type.upper()])

    container = Container(app_config_path)

    ingest_service = container.dispatcher().get_service(DONATION_SERVICE_MAPPER[data_source])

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
    arg_parser.add_argument ('--data_source', required=True, metavar='<data_source>')
    arg_parser.add_argument('--app_config_path', required=False, default=None, metavar='<app_config_path>')
    #arg_parser.add_argument('--env', default='local', metavar='<env>')

    # Parse expected argument parameters
    args, unknown = arg_parser.parse_known_args(argv)

    ingestion_process(args.source_data_path, args.file_type, args.output_dir_path, args.data_source, args.app_config_path)

if __name__ == "__main__":
    main()