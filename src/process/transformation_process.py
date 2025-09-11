import argparse
import sys

from constant.pipeline import DONATION_PER_DAY_FILE_NAME, DONATION_CLEAN_FILE_NAME
from container.main_container import Container
from service.transform_donation_service import TransformDonataionService
from constant.spark_constants import WriteMode, DataFormat, READ_FORMATS


#def main(spark, s3_source_path, s3_output_path, onelake_output_path, data_source, file_type, write_format, read_options, write_mode=WriteMode.ERROR_IF_EXISTS, env=None, **kwargs):
def transform(source_data_path: str, input_file_type: str, output_dir_path: str, env: str):

    print("******* Process starts ******")

    file_type_enum = DataFormat(DataFormat[input_file_type.upper()])

    container = Container(env)

    transform_service: TransformDonataionService = container.transform_service()

    output_path = f"{output_dir_path}/{DONATION_CLEAN_FILE_NAME}"
    df_transformed = transform_service.transform(source_data_path, file_type_enum, output_path)

    output_path_donation_per_day = f"{output_dir_path}/{DONATION_PER_DAY_FILE_NAME}"
    transform_service.get_donation_per_day(df_transformed, output_path_donation_per_day)

    print("******** Process Ends ******")

def main(argv=None):
    # If argv is None, use the actual command-line arguments
    if argv is None:
        argv = sys.argv[1:]

    # Setup expected argument parameters
    arg_parser = argparse.ArgumentParser(description="")
    arg_parser.add_argument('--source_data_path', required=True, metavar='<source_data_path>')
    arg_parser.add_argument('--output_dir_path', required=True, metavar='<output_dir_path>')
    arg_parser.add_argument('--input_file_type', required=True, metavar= '<file_type>', choices=READ_FORMATS)
    arg_parser.add_argument('--env', default='local', metavar='<env>')

    args, unknown = arg_parser.parse_known_args(argv)

    transform(args.source_data_path, args.input_file_type, args.output_dir_path, args.env)


if __name__ == "__main__":
    main()