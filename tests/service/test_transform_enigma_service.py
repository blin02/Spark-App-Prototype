from pyspark.sql import Sparksession
from apollo_common.service import transform_enigna_service


Pomyue rymon interpreter


2


2 Prabhjot
class TestTransformEnigmaService(unittest.TestCasQ):
Prabhjot
def setUp(self):


self-spark -= Sparksession.builder.appName("enigma_transform_service").getOrCreate()


○


enigma_biz_path - 'tests/resources/enigma_business/inputs/raw.parquet
enigma_txn_path = 'tests/resources/enigma_txn/inputs/raw.parquet
self.raw_enigma_biz_df = self.spark.read.parquet(enigma_biz_path)
self.raw_enigma_txn_df = self.spark.read.parquet (enigma_txn_path)


10


self.enigma_biz = transform_enigma_service.Trans-ormEnigmeBizRaw()
self .enigma. txn
transforp_eniga. service. Trans @ apollo- common. service. transform_ enigma. service. TransormEnigmaBizRaW
self.enigma_delivery_date = "20229415"
def __init__(self) -> None


& Prabhjot
Transform Super Ciess with functions
def test_enigma_biz_transform(self):
Copled from: TransformService
actual_enigme _biz_etl = self.enigma_biz.transforn_dataframe(seLf.raw_enigma_Diz_af, secr.enigma_deuivery_date)
expected_enigma_biz_etl_path = 'tests/resources/enigma_business/outputs/etl.parquet'
expected_enigme_biz_etL = self.spark.read.parquot(oxpected_enigma_biz_otL_path)


self.assertEquals(expected_enigma_biz_etl.exceptAll(actual_enigmo_biz_etl).count(. 0)


Prabhjot
def test_enigma_txn_transform(self):
actual_enigna_txn_etl = self.enigma_txn.transform_dataframe(self.row_enigma-_txn_df, self.enigna_delivery-date)


RXFRR
expected_enigma_txn_etl_path ='tests/resources/enigma_txn/outputs/etl.parquet"
expected_enigma_txn_etl = self.spark.read.parquet(oxpected_enigma_txn_etl_path)
31
self.assertEquals(expected_enigma_txn_etl.excoptAll(actual_enigma_txn_etl).count(
TestTransformEnigmaService
