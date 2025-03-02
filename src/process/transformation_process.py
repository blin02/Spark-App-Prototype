
import argparse

from container.container import Container
#from service import transform_zoominfo_service
from service.transform_service import TransformService
from constant import spark_constants
from constant.service_mapper import TRANSFORM_SERVICE_MAPPER
from constant.common_constants import ARGS_KEY_VALUE_PAIR_HELP
from util import spark_util
from util import argparser_util
from constant.spark_constants import WriteMode


def main(spark, s3_source_path, s3_output_path, onelake_output_path, data_source, file_type, write_format, read_options, write_mode=WriteMode.ERROR_IF_EXISTS, env=None, *kwargs):

    print("******* Process starts ******")

    container = Container(env)

    if spark is None:
        is_onelake = True if onelake_output_path else False
        spark = container.spark_session_service().get_spark_session("apollo_transformation", is_onelake)


    transform_service: TransformService = container.dispatcher().get_service(TRANSFORM_SERVICE_MAPPER[data_source])()


    df = spark_util.read_dataframe(spark, s3_source_path, file_type, read_options)


    df_transformed = transform_service.transform_dataframe(df, *kwargs)


    if s3_output_path:
        spark_util.write_dataframe(df_transformed, s3_output_path, write_format, write_mode)


    if onelake_output_path:
        spark_util.write_dataframe(df_transformed, onelake_output_path, write_format, write_mode)


    print("******** Process Ends ******")


if __name__ == "__main__"

    argparser = argparse.ArgumentParser(description="")

    argparser. add_argument('--s3_source_path', required=True, metavar='<s3_source_path>')
    argparser.add_argument('--s3_output_path', metavar='<s3_output_path>')
    argparser.add_argument('--onelake_output_path', metavar='<onelake_output_path>')
    argparser.add_argument ('--data_source', required=True, metavar='<data_source>')
    argparser.add_argument('--file_type', required=True, metavar= '<file_type>', choices=spark_constants.READ_FORMATS)
    argparser.add_argument('--write_format', required=True, metavar='<write_format>', choices=spark_constants.READ_FORMATS)
    argparser.add_argument('--env', metavar='<env>')
    argparser.add_argument('--read_options', metavar= '<read options>', nargs="+", help=ARGS_KEY_VALUE_PAIR_HELP)
    argparser.add_argument('--write_mode, metavarsrswrite _mode>', default=WriteMode.ERROR_IF_EXISTS, choices=spark constants.WRITE_MODE)
    argparser.add_argument('--extra', metavar='<key_value_pair>', nargs="+", help=ARGS_KEY_VALUE_PAIR_HELP)
    args, unknown = argparser.parse_known_args()


    s3_source_path = args.s3_source_path
    s3_output_path = args.s3_output_path
    onelake_output_path = args.onelake_output_path
    data_source = args.data_source
    file_type = args.file_type
    write_format = args.write_format
    env = args.env
    read_options = argparser_util.parse_key_value_pairs(args. read_options, "=")
    write_mode = args.write_mode
    extra_args = argparser_util.parse_key_value_pairs(args.extra, "=")

    main(None, s3_source_path, s3_output_path, onelake_output_path, data_source, file_type, write_format, read_options, write_mode, env, **extra_args)
