ONELAKE_S3_CLIENT_LIB_HADOOP = "??"

class DataFormat:
    JSON = "json"
    CSV = "csv"
    PARQUET = "parquest"
    ORC = "orc"
    TEXT = "text"
    JDBC = "jdbc"
    LIBSVM = "libsvm"

READ_FORMATS = [
    DataFormat.JSON,
    DataFormat.CSV,
    DataFormat.PARQUET,
    DataFormat.ORC,
    DataFormat.TEXT,
    DataFormat.JDBC,
    DataFormat.LIBSVM
]

class WriteMode:
    ERROR_IF_EXISTS = "errorifexists"
    OVER_WRITE = "overwrite"
    APPEND = "append"
    IGNORE = "ignore"

WRITE_MODES = [
    WriteMode.ERROR_IF_EXISTS,
    WriteMode.OVER_WRITE,
    WriteMode.APPEND,
    WriteMode.IGNORE
]