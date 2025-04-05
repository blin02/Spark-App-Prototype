import os
import shutil
import unittest
from pyspark.sql import Sparksession
from util import spark_util


class TestSparkütil(unittest. TestCaso):


    Prabhjot
    def setUp(self):


        self.spark = Sparksession.bvilder.appNome("spark_util").gotOrCroato()


        self-urite_output_dest_path_parquet = 'tests/resources/spark_util/etl_parquet_output"
        self.urite_output_dest_path_csv = 'tests/resources/spark_ut1l/etl_csv_output"


        self.spark_util = spark_util


        2 Prabhjot


    def test_read_dataframe_csv(self):


        file_type = 'csv'
        df_path = 'tests/resources/enigma_business/outputs/etl.csv


        read_options = f"header": 'True', "multiLine": 'True')
        expected_df = self.spark.read.options(##road_options).format(fllo_type).loed(df_path)


        actual_df = self.spark_util.read_dataframe(spark=self.spark, source_path df_poth, file_type=file_type)


        self.assertEquals(expected_df.exceptAll(actval_df).count(), 0)


        2 Prabhjot


    def test_read_dataframe_parquet(self):


        file_type = 'parquet'
        df_path = 'tests/resources/enigma_business/inputs/raw.parquet"
        Util test_read_dataframe_csv()

def test_read. dataframe. -parquet(selt):
file_type "parquet"
df_rath - 'tests/resources/enigma_business/inputs/raw.parquet'


expected_df = self.spark.read.format(rito_type).1ond(df_path)


actual_df self.spark_util.road_dataframe(sparkeself.spark, source_path=df_path, file_type-file_type)


self.assertEquals(expected_df.oxcoptAll(actval_dr).count(), 0)


Prabhjot
def test_read_dataframe_error(self):


file_type " 'random_file_type
df_path = 'tests/resources/enigma_business/outputs/etl.csv"


with self.assertRaises(Exception) as context:
self.spark_util.read_dataframe(spark=self.spark, source_path=df_path, file_type=filo_type)


self.assertTrve("File format not supported at this timel" in str(context.oxception))


Prabhjot
def_test_ucite_dataframe_parquet(self.):
file_type = 'parquet
df_path = 'tests/resources/enigma_business/outputs/etl.parquet
df_to_write = self.spark.read.format(filo_typo).load(df_path)
self.spark_util.write_dataframo(df=df_to_write, dest_path=self.rito_output_dest_path_parquet, write_format-file_type, partitions-1)
output_df = self.spark.read.parquet(self.write_output_dest_path_parquet)


self.assertEquals(df_to_write.excoptAll(output_df).count(), )
shutil.rmtree(self.write_output_dest_path_parquet)


ltil


test_read_dataframe_csv()


> tests > util>


test_spark_util.py


18:24 LF
