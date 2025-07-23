import unittest
from util import spark_util
from pyspark.sql import SparkSession
from service import transform_donation_service


# class TestTransformEnigmaService(unittest.TestCase):
#
#     def setUp(self):
#         self.spark = SparkSession.builder.appName("donation_transform_service").getOrCreate()
#         donation_test_data_path = 'tests/resources/donations_1.json'
#
#         spark.util.read_dataframe(spark: SparkSession, source_path: str, file_type: str, read_options: dict = None):
#
#         self.raw_enigma_biz_df = self.spark.read.parquet(enigma_biz_path)
#         self.raw_enigma_txn_df = self.spark.read.parquet (enigma_txn_path)
#
#         self.enigma_biz = transform_enigma_service.TransformEnigmaBizRaw()
#         #self.enigma_txn = transform_enigma_service.TransformEnigmaTxnRaw()
#         self.enigma_delivery_date = "20229415"
#
#
#     def test_enigma_biz_transform(self):
#         actual_enigma_biz_etl = self.enigma_biz.transform_dataframe(self.raw_enigma_biz_df, self.enigma_delivery_date)
#         expected_enigma_biz_etl_path = 'tests/resources/enigma_business/outputs/etl.parquet'
#         expected_enigma_biz_etl = self.spark.read.parquet(expected_enigma_biz_etl_path)
#
#         self.assertEquals(expected_enigma_biz_etl.exceptAll(actual_enigma_biz_etl).count(), 0)
#
#     def test_enigma_txn_transform(self):
#         actual_enigma_txn_etl = self.enigma_txn.transform_dataframe(self.raw_enigma_txn_df, self.enigna_delivery_date)
#
#         expected_enigma_txn_etl_path = 'tests/resources/enigma_txn/outputs/etl.parquet'
#         expected_enigma_txn_etl = self.spark.read.parquet(expected_enigma_txn_etl_path)
#
#         self.assertEquals(expected_enigma_txn_etl.excoptAll(actual_enigma_txn_etl).count(), 0)