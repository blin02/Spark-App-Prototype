#more to com
fron pyspark.sql import Sparksession, DataFrame
from apollo_common.util import devexchange_util
from apollo_common.constant import spark_constants
from apollo common.constant.spark constants import WriteMode


name=None, client_id=None, client_secret=None, dev_exchange_api_url=None,
def get_onelake_spark_session
(app_
api_env-None, hadoop_version="2.8"):
any OneLake Direct Write S3 bucket as well regular LOB S3 bucket.
"""This function returns spark session that can
access


the following pre-installed in EMR cluster: onelake-s3-client_hadoop-<Hadoop version>_<Scala vers ion>-<lib version>.
Currently onelake-s3-client_hadoop-2.8_2.11-1.3.jar or onelake-s3-client_emr_hadoop-3,2_2.12-1.0.1.jar depends on the Hadoop version
It requires
Follow instruction here: https://github.cloud.capitalone.com/onelake/onelake- -s3-cli 1ent/tree/hadoop-3.2


@author
Jr-wei
Zeng


@param app_name: The application name
@param client_id: The client ID of the exchange App used to retrieve the Bear token
@param client secret
The client secret of the exchange App used
to


retrieve the Bear token
@param dev_exchange_api_urlt
Gparam api env:
@param hadoop_version:


@return:
spark


spark session object


None
devexchange_util.get_exchange_access_token(client_id, client_secret, dev_exchange_api_url)
oauth_token


spark_constants. ONELAKE S3_CLIENT_LIB_HADOOF
onelake_s3_client


spark = SparkSession.builder.appName(app_name)
.config("spark.hadoop. fS. s3a.s3.client." factory. impl", onelake_s3.client)
.config("spark.hadoop.fs.s3a.server-side encryption-algorithm", "AES256")
.config ("spark hadoop.fs.s3a.connection. maximuim"
100)


.config("environment"
aDi_env.upperi))


.conf fiol "appT Token"
oauth token
.getorcreate()


return


spark


def read,
dataframe(spark: Sparksession, source_path: str, file_typet str, read_options: dict m None)t
will read in the esv fite for the data and
Thit function


cast every column to string type to prepare for masking
tparam sparkt spark session for reading dataframe
path: strino 53 source path for input files
tparam source


sparam file typet strino specifies file type that NilI be read (currently supports: json, csv, parquet, orc, text, jdbe, libsvm)
tparam read options: string dataframe spark.read.options() input for file


@return dft dataframe that was
read in
I


if file _type. lovert)
-


"csy" and read options is None
read optioht
("header") 'True
"nultiline"! 'True')


it file
tvne net in


spark_constants.READ_FORMATS:
raise Exception("File format not supported at this tine!")


if read ontione:
spart. read options(ssread options). format(file, type).1 load(s source_path)
elset
spart. read. format(file_type). load(source_path)
return


write dataframeieft Dataframe


dest_ pathi str, write_formatt str, write_nodet str


is Tunction will vrite the
data inte parquet files
E
catafrane


WriteMode.ERROR_IF_EXISTS, partitions: int


None, write_options: dict


None)


te write
erstpath string S3 destination path for
output files
ie_fermatt string specifies file format that will be wriften
nodet string specifies writing mode (i.e. errorifexists, overvrite, append, ignore)
eart itlens
numbe
ef partitions Tf it


is larger than the current partitions, it will repartition; if smaller, it will caalesce.


intlpartitions)
sf.red.getNumPartitions()t
PEeartitiar pertitions)
ritons s
petNumPartitions();


gf.calesce
Partitions


E PESARS
"
opt bonat


LER,


eptions).formatlwrite_format) modelurite mode). save(dest_path)


Tie-fera


format).modelwrite_mode


savefdest.


path)
