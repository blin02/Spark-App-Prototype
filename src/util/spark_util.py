from pyspark.sql import SparkSession, DataFrame
#from util import devexchange_util
from constant import spark_constants
from constant.spark_constants import WriteMode


# def get_onelake_spark_session(app_name=None, client_id=None, client_secret=None, dev_exchange_api_url=None, api_env=None, hadoop_version="2.8"):
#
#     """This function returns spark session that can access any OneLake Direct Write S3 bucket as well regular LOB S3 bucket.
#     It requires the following pre-installed in EMR cluster: onelake-s3-client_hadoop-<Hadoop version>_<Scala vers ion>-<lib version>.
#     Currently onelake-s3-client_hadoop-2.8_2.11-1.3.jar or onelake-s3-client_emr_hadoop-3.2_2.12-1.0.1.jar depends on the Hadoop version
#     Follow instruction here: https://github.cloud.capitalone.com/onelake/onelake- -s3-cli 1ent/tree/hadoop-3.2
#
#     @param app_name: The application name
#     @param client_id: The client ID of the exchange App used to retrieve the Bear token
#     @param client_secret: The client secret of the exchange App used to retrieve the Bear token
#     @param dev_exchange_api_url:
#     Gparam api_env:
#     @param hadoop_version:
#
#     @return: spark session object
#     """
#
#     spark = None
#
#     oauth_token = devexchange_util.get_exchange_access_token(client_id, client_secret, dev_exchange_api_url)
#
#     onelake_s3_client = spark_constants.ONELAKE_S3_CLIENT_LIB_HADOOP
#
#
#     spark = SparkSession.builder.appName(app_name) \
#         .config("spark.hadoop.fS.s3a.s3.client.factory.impl", onelake_s3_client) \
#         .config("spark.hadoop.fs.s3a.server-side encryption-algorithm", "AES256") \
#         .config("spark.hadoop.fs.s3a.connection.maximum", 100) \
#         .config("environment", api_env.upper()) \
#         .config("appToken", oauth_token) \
#         .getOrCreate()
#
#
#     return spark


def read_dataframe(spark: SparkSession, source_path: str, file_type: str, read_options: dict = None):
    """
    This function will read the data into a DataFrame from the specified source file.
    If the file_type is csv and there is no read_options passed, it will create read_options as {"header": 'True', "multiline": 'True'}
    @param spark: Spark session for reading dataframe
    @param source_path: string 53 source path for input files
    @param file_type: string specifies file type that will be read (currently supports: json, csv, parquet, orc, text, jdbe, libsvm)
    @param read_options: string dataframe spark.read.options() input for file

    @return df:
    """

    if file_type.lower() == "csv" and read_options is None:
        read_options = {"header": 'True', "multiline": 'True'}

    if file_type not in spark_constants.READ_FORMATS:
        raise Exception("File format not supported at this tine!")


    if read_options:
        df = spark.read.options(**read_options).format(file_type).load(source_path)
    else:
        df = spark.read.format(file_type).load(source_path)

    return df


def write_dataframe(df: DataFrame, dest_path: str, write_format: str, write_mode: str = WriteMode.ERROR_IF_EXISTS,
                    partitions: int = None, write_options: dict = None):
    """
    This function will write the data into parquet files

    @param df: Dataframe to write
    @param dest_path: String S3 destination path for output files
    @param write_format: string specifies file format that will be written
    @param write_mode: String specifies writing mode (i.e. errorifexists, overvrite, append, ignore)
    @param partitions: Number of partitions. If it is larger than the current partitions, it will re-partition; if smaller, it will coalesce.
    """

    if partitions:
        partitions = int(partitions)
        if partitions > df.rdd.getNumPartitions():
            df = df.repartition(partitions)
        elif partitions < df.rdd.getNumPartitions():
            df = df.coalesce(partitions)

    if write_options:
        df.write.options(**write_options).format(write_format).mode(write_mode).save(dest_path)
    else:
        df.write.format(write_format).mode(write_mode).save(dest_path)
