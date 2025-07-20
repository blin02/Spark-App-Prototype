import argparse

from constant.pipeline import DONATION_RAW_FILE_NAME
#from container.main_container import Container
from service.ingest_donation_service import IngestDonationService
from constant.spark_constants import WriteMode, DataFormat, READ_FORMATS


#def ingestion_process(spark, s3_source_path, s3_output_path, onelake_output_path, data_source, file_type, write_format, read_options, write_mode=WriteMode.ERROR_IF_EXISTS, env=None, **kwargs):
def ingestion_process(source_data_path: str, file_type: str, output_dir_path: str, env: str):
    print("******* Process starts ******")

    file_type_enum = DataFormat(DataFormat[args.file_type.upper()])

    # container = Container(env)
    #
    # ingest_service: IngestDonationService = container.dispatcher.get_service(IngestDonationService)()

    ingest_service = IngestDonationService()

    output_path = f"{output_dir_path}/{DONATION_RAW_FILE_NAME}"

    ingest_service.ingest_data(source_data_path, file_type_enum, output_path)


    print("******** Process Ends ******")


if __name__ == "__main__":

    argparser = argparse.ArgumentParser(description="")

    # Setup expected argument parameters
    arg_parser = argparse.ArgumentParser(description="")
    arg_parser.add_argument('--source_data_path', required=True, metavar='<source_data_path>')
    arg_parser.add_argument('--output_dir_path', required=True, metavar='<output_dir_path>')
    arg_parser.add_argument('--file_type', required=True, metavar= '<file_type>', choices=READ_FORMATS)
    arg_parser.add_argument('--env', default='local', metavar='<env>')

    # Parse expected argument parameters
    args, unknown = arg_parser.parse_known_args()

    ingestion_process(args.source_data_path, args.file_type, args.output_dir_path, args.env)