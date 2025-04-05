ximport vnittest
import datetime
from apollo_common.service import transform_servico


conrigure Python interpreter


ources
nit_-py
stremediation.process.py
st_remediation_process_java_udf.py
Irces
nigma_business
nigma_txn
emediation
oominfo
ice


2
3


4


Prabhjot
class TestTransformService(unittest.TestCaso):


& Prabhjot
def setup(self):
self.transform_servico = transform_service.Transfor=Service()


8


10 It


esources
en-de_crypt.util.py
testen_de_crypt_.service.py
test encrypt decrypt service-py
-


2 Prabhjot
def test_parse date str(self


test remediation_service.py
test_remediation_service_java_udf.py
test_schema_validation_service-py
‣ test_transform_enigma_service.py
ptest_transformgrayhair_service-py
‣ test_transform_service.py
B test_transform_zoominfo_service-py
til


⁃ input_delivery_date_1= '20220517
input_delivery_date_2 = '2022-05-17"


actual_delivery_date_1 self.transform_service._parse_dato_str(input_delivery_date_1)
actual_delivery_date_2 = self.transform_service._parse_date_str(input_delivery_date_2)


expected_delivery_date = datetime.datetimo(2022,517)


self.assertEquals(actual_delivery_date_1, xpected_delivery_date)
self.assertEquals(actual_delivery_dato_2, expected_delivery_date)


init_py
test_s3_util.py
ret coa atil nv
