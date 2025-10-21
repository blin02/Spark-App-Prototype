import logging
from pyspark.sql import SparkSession, DataFrame
from constant import spark_constants
from constant.spark_constants import WriteMode, DataFormat

logger = logging.getLogger(__name__)

def get_spark_session(app_name: str, master="local[*]") -> SparkSession:
    """
    Function that get or create a Spark session.

    :param app_name: Application name
    :param master: master URL is the entry point that tells the Spark app where and how to run.
        Default value is "local[*]". Master URL can also be set with --master flag via spark-submit.
        Possible values:
            1) "local[*]" -> run everything on this single machine.
            2) "yarn" -> use YARN ResourceManager which is master node in Cluster mode
            3) "spark://..." -> on Spark's own Standalone cluster manager
            4) "mesos://..." -> on an Apache Mesos cluster
            5) "k8s://..." -> on a Kubernetes cluster
    :return: a SparkSession object
    """

    spark_session = SparkSession.getActiveSession()

    # Check if a Spark session is existing and matching the App name and master setting
    if spark_session is None or not (spark_session.conf.get("spark.app.name") == app_name and spark_session.conf.get("spark.master") == master):
        spark_session = SparkSession.builder \
            .appName(app_name) \
            .master(master) \
            .getOrCreate()

    return spark_session


def read_dataframe(spark: SparkSession, source_path: str, file_type: DataFormat, read_options: dict = None):
    """
    This function will read the data into a DataFrame from the specified source file.
    If the file_type is csv and there is no read_options passed, it will create read_options as {"header": 'True', "multiline": 'True'}
    :param spark: Spark session for reading dataframe
    :param source_path: string 53 source path for input files
    :param file_type: enum specifies file type of source data (currently supports: json, csv, parquet, orc, text, jdbe, libsvm)
    :param read_options: dictionary of string keys and primitive-type values for read options. If DataFormat is csv, default read options is set to {'header': 'True', 'multiline': 'True'}. Note, different type has different properties. Reference https://spark.apache.org/docs/latest/sql-data-sources.html

    :return df: DataFrame object that contains the data
    """
    file_type_value = file_type.value

    # if file_type_value not in spark_constants.READ_FORMATS:
    #     raise Exception("File format not supported at this tine!")

    if file_type_value.lower() == "csv" and read_options is None:
        read_options = {"header": 'True', "multiline": 'True'}

    if read_options:
        df = spark.read.options(**read_options).format(file_type_value).load(source_path)
    else:
        df = spark.read.format(file_type_value).load(source_path)

    return df


def write_dataframe(df: DataFrame, dest_path: str, write_format: DataFormat, write_mode: WriteMode = WriteMode.ERROR_IF_EXISTS,
                    partitions: int = None, write_options: dict = None):
    """
    This function will write the data in DataFrame to specified output path and write format.

    :param df: Dataframe to write
    :param dest_path: String S3 destination path for output files
    :param write_format: enum specifies file format that will be written
    :param write_mode: String specifies writing mode (i.e. errorifexists, overvrite, append, ignore)
    :param partitions: Number of partitions. If it is larger than the current partitions, it will re-partition; if smaller, it will coalesce.
    :param write_options: dictionary of string keys and primitive-type values for write options
    """

    write_format_value = write_format.value
    write_mode_value = write_mode.value

    if partitions:
        partitions = int(partitions)
        if partitions > df.rdd.getNumPartitions():
            df = df.repartition(partitions)
        elif partitions < df.rdd.getNumPartitions():
            df = df.coalesce(partitions)

    if write_options:
        df.write.options(**write_options).format(write_format_value).mode(write_mode_value).save(dest_path)
    else:
        df.write.format(write_format_value).mode(write_mode_value).save(dest_path)
