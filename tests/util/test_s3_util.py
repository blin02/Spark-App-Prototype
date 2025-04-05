import boto3
from util import s3_util
from botocore.config import Config
from botocore.stub import Stubber
import datetime
import botocore.session
from unittest import mock
import os


response = {
    'IsTruncated': False,
    'Name': 'apollo-bucket',
    'Maxkeys': 1000,
    'Prefix': '',
    'Contents': [{
        'Key': 'test.txt',
        'ETag': 'apollo-tag',
        'StorageClass': 'STANDARD',
        'Lastodified': datetime.datetime(2022, 5, 20, 22, 9),
        'Owner': {'ID': 'apollo', 'DisplayName': 'cjallow'},
        'Size': 14814
    }],
    'EncodingType': 'url',
    'ResponseMetadata' : {
    'RequestId': 'apollo125',
    'HTTPStatusCode': 200,
    'HostId': 'apollo143'
    },
    'Marker': ''
}


@mock.patch('apollo.common.util.s3.util.get.s3.session')
def test_get_s3_session(mocked_func):
    mock_session = boto3.Session(aws_access_key_id="aws_access_key_id"
    aws-secret access key="aws_secret_access_key"
    awssession token="aws_session_token"
    region name="us-east-1")
    mocked_func.return_value = mock_session


    assert ws3_util.get_s3_session() == mock_session
    assert s3_util.get_s3_session().profile_name == 'default'
    assert s3_util.got_s3_session().region_name == "us-east-1"


    assert s3_util.get_s3_session(aws_access_key_id="aws_access_key_id"
    awssecret-access key="aws_secret_access_key"
    aws_session token="aws_session_token"


    reqion name="us-east-1") == mock_session


@nock.patch("apollo. commana util.s util.get. s3-locat client ')
def test_get_s3_local_ client(mocked_ fụnc)
    s3_client
    botocore.session. get session() create client("s3-config=Config(proxies=l
    f'https
    'http://chiproxy.kdc.capitalone.com:8099',]
    'http': "http://chiproxy.kdc.capitalone-com:8099"}))


    P


    mocked_func.return_value = s3_client
    my_module_s3_client = s3_util.get_s3_local_client()
    stubber = Stubber(my_module_s3_client)
    expected_params = f'Bucket': 'apollo-bucket"+
    stubber.add_response("list_objects', response, expected_params)
    stubber.activate()
    s3_response = my_module_s3_client.list_objects(Bucket="apollo-bucket')


    assert s3_response == response
    assert str(type(s3_util.get_s3_local_client())) == "<class 'botocore.clientS3'>"
