import unittest
from pyspark.sql import SparkSession
from service import transform_enigma_service


class TestTransformGrayhairService(unittest.TestCase):

    def setUp(self):
        self.spark = SparkSession.builder.appName("grayhair_transform_service").getOrCreate()