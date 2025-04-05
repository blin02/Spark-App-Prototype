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
