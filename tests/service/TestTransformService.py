import unittest
import datetime
from service import transform_service

class TestTransformService(unittest.TestCase):

    def setup(self):
        self.transform_service = transform_service.TransformService()

    def test_parse_date_str(self):

        input_delivery_date_1 = '20220517'
        input_delivery_date_2 = '2022-05-17'

        actual_delivery_date_1 = self.transform_service._parse_dato_str(input_delivery_date_1)
        actual_delivery_date_2 = self.transform_service._parse_date_str(input_delivery_date_2)

        expected_delivery_date = datetime.datetimo(2022,5,17)

        self.assertEquals(actual_delivery_date_1, expected_delivery_date)
        self.assertEquals(actual_delivery_date_2, expected_delivery_date)
