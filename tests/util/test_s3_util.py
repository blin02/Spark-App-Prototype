# import boto3
# from util import s3_util
# from botocore.config import Config
# from botocore.stub import Stubber
# import datetime
# import botocore.session
# from unittest import mock
# import os
#
#
# response = {
#     'IsTruncated': False,
#     'Name': 'apollo-bucket',
#     'Maxkeys': 1000,
#     'Prefix': '',
#     'Contents': [{
#         'Key': 'test.txt',
#         'ETag': 'apollo-tag',
#         'StorageClass': 'STANDARD',
#         'Lastodified': datetime.datetime(2022, 5, 20, 22, 9),
#         'Owner': {'ID': 'apollo', 'DisplayName': 'cjallow'},
#         'Size': 14814
#     }],
#     'EncodingType': 'url',
#     'ResponseMetadata' : {
#         'RequestId': 'apollo125',
#         'HTTPStatusCode': 200,
#         'HostId': 'apollo143'
#     },
#     'Marker': ''
# }
#
#
# @mock.patch('apollo.common.util.s3.util.get.s3.session')
# def test_get_s3_session(mocked_func):
#     mock_session = boto3.Session(aws_access_key_id = "aws_access_key_id",\
#                                  aws_secret_access_key = "aws_secret_access_key",\
#                                  aws_session_token = "aws_session_token",\
#                                  region_name = "us-east-1")
#
#     mocked_func.return_value = mock_session
#
#     assert s3_util.get_s3_session() == mock_session
#     assert s3_util.get_s3_session().profile_name == 'default'
#     assert s3_util.get_s3_session().region_name == "us-east-1"
#     assert s3_util.get_s3_session(aws_access_key_id = "aws_access_key_id", aws_secret_access_key = "aws_secret_access_key", aws_session_token = "aws_session_token", reqion_name = "us-east-1") == mock_session
#
#
# @mock.patch('apollo.common.util.s3_util.get.s3_locat_client')
# def test_get_s3_local_client(mocked_func):
#     s3_client = botocore.session.get_session().create_client('s3', config = Config(proxies={'https': 'http://chiproxy.kdc.capitalone.com:8099', 'http': 'http://chiproxy.kdc.capitalone-com:8099'}))
#
#
#     mocked_func.return_value = s3_client
#     my_module_s3_client = s3_util.get_s3_local_client()
#     stubber = Stubber(my_module_s3_client)
#     expected_params = {'Bucket': 'apollo-bucket'}
#     stubber.add_response('list_objects', response, expected_params)
#     stubber.activate()
#     s3_response = my_module_s3_client.list_objects(Bucket='apollo-bucket')
#
#     assert s3_response == response
#     assert str(type(s3_util.get_s3_local_client())) == "<class 'botocore.client.S3'>"
#
#
# @mock.patch('apollo_common.util.s3_util.get_s3.session')
# @mock.patch('apollo_common.util.s3_util.get_s3_local_client')
# def test_get_client (mocked_funcA, mocked_funcB):
#     s3_client = botocore.session.get_session().create_client('s3', config=Config(proxies={'https': 'http://chiproxy.kde.capitalone.com:8099','http': 'http://chiproxy.kdc.capitalone.com:8099'}))
#
#     session = boto3.Session(aws_access_key_id="aws_access_key_id", aws_secret_access_key="aws_secret_access_key", aws_session_token="aws_session_token", region_name="us-east-1")
#
#     mocked_funcA.return_vale = s3_client
#     my_module_s3_client = s3_util.get_s3_client()
#
#     assert my_module_s3_client.meta.service_model.service_name == 's3'
#     assert my_module_s3_client.meta.region_name == "us-east-1"
#     with mock.patch.dict(os.environ, {"ENV_VARIABLE_KEY": "apollo_env", "apollo_eny": "Good"}):
#         mocked_funcB.return_valve = session
#         my_module_s3_client_param = s3_util.get_s3_client(aws_access_key_id="aws_access_key_id", aws_secret_access_key="aws_secret_access_key", aws_session_token="aws_session_token", region_name="us-east-1")
#     assert my_module_s3_client_param.meta.endpoint_url == 'https://s3.amazonaws.com'
#
#
# @mock.patch('apollo_common.util.s3_util.get_s3.session')
# def test_get_s3_resource (mocked_func):
#     session = boto3.Session(aws_access_key_id="aws_access_key_id", aws_secret_access_key="aws_secret_access_key", aws_session_token="aws_session_token", region_name="us-east-1")
#
#     mocked_func.return_value = session
#     my_module_s3_resource = s3_util.get_s3_resource()
#     assert my_module_s3_resource.meta.service_name == 's3'
#     assert str(type(my_module_s3_resource)) == "<class 'boto3.resources.factory.s3.ServiceResource'>"
