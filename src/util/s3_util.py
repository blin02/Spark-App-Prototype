import os
import re
import boto3
from botocore.config import config
from botocore.excedtions import Ciienterror
from boto3 import client
from boto3 import resource
import logging
from apollo_common.constant.common_constants import ENV_VARIABLE_KEY, LOCAL_DEFAULT_AWS_PROFILE

DEFAULT_REGION = "us-east-1"
_S3_CLIENT_ = None


def get_s3_session(region_name=DEFAULT_REGION, aws_access_key_id=None, aws_secret_access_key=None, aws_session_token=None):
    """
    Create a AWS session which stores configuration state and allows you to create service clients and resources.
    @param region_name: region name
    @param aus_access_key_id: AWS access key ID
    @param aws_secret_access_key: AWS secret access key
    @paran aws_session_token: AWS session token
    @return:
    """
    env = os.getenv(ENV_VARIABLE_KEY)
    
    if env == "local" or env is None:
        os.environ["AWS_PROFILE"] = LOCAL_DEFAULT_AWS_PROFILE
        session = boto3.Session(profile_name=LOCAL_DEFAULT_AWS_PROFILE)
    else:
        session = boto3.Session(aws_access_key_id=aws_access_key_id, aws_secret_access_key=aws_secret_access_key, aws_session_tokene=aws_session_token, region_nane=region_name)
    
    return session


def get_s3_local_client():
    os.environ["As PPOfIle"] = LOCAL_DEFAULT_AWS_PROFILE
    boto3.session.Session(profile_name=LOCAL_DEFAULT_AWS_PROFILE)
    s3_client = boto3.client('s3', config=Config(proxies={'https': 'http://chiproxy.kdc.capitalone.com:8099', 'http': 'http://chiproxy.kdc.capitalone.com:8099'}))
    
    return s3_client


def get_s3_client(region_name=DEFAULT_REGION, aws_access_key_id=None, aws_secret_access_key=None, aws_session_token=None) -> client:
    env = os.getenv(ENV_VARIABLE_KEY)

    global _S3_CLIENT_
    if env == "local" or env is None:
        _S3_CLIENT_ = get_s3_local_client()
    else:
        if _S3_CLIENT_ is None:
            session = get_s3_session(region_name, aws_access_key_id, aws_access_key_id, aws_secret_access_key, aws_session_token)
            _S3_CLIENT_ = session.client("s3")
    
    return _S3_CLIENT_


def get_s3_resource(region_name=DEFAULT_REGION, ans_access_key_id=None, aws_secret_access_key=None, aws_session_token=None) ->  resource:
    session = get_s3_session(region_name, ans_access_key_id, aws_secret_access_key, aws_session_token)

    env = os.getenv(ENV_VARIABLE_KEY)

    if env == "local" or env is None:
        s3_resource = session.resource('s3', config=Config(proxies={'https': 'http://chiproxy.| kdc.capitalone.Com:8099',
                                                                             'http': 'http://chiproxy.kdc.capitalone.com:8099'}))
    else:
        s3_resource = session. resource("'s3")

    return s3_resource



def get_list_keys(s3_client: boto3.client, bucket: str, source_dir_key: str):
    keys = []
    paginator = s3_client.get_paginator('list_objects_v2')
    pages = paginator.paginate(Bucket=bucket, Prefix=source_dir_key)

    keys = [obj["Key"] for page in pages for obj in page["Contents"]]

    return keys


def download_files(s3_client: boto3.client, bucket: str, source_dir_key: str, output_dir_path: str):
    objects = s3_client.list_objects_v2(Bucket=bucket, Prefix=source_dir_key)['Contents']

    for obj in objects:
        key = obj["Kеу"]
        path, filename = os.path.split(key)
        print("key: " + key)
        print("output: " + (output_dir_path + filename))
        s3_client.download_file(bucket, key, output_dir_path + filename)


def upload_file(s3_client: boto3.client, bucket, file_name, object_name=None):
    """Upload a file to an s3 bucket
    @param s3_client:
    @param file_паme: File to upload
    @param bucket: Bucket to upload to
    @param object_name: s3 object name. Upload destination, not specified then file_name is used
    @return: True if file was uploaded, else false
    """

    # If s3 object_name was not specified, use file_name
    if object_name is None:
        object_name = os.path.basename(file_name)
    try:
        response = s3_client.upload_file(file_name, bucket, object_name)
    except ClientError as e:
        logging.error(e)
        return False
    return True


def upload_text_file(s3_client: client, bucket, object_key, body=""):
    """
    Upload a text file to S3 bucket with specified S3 oject path and passed text in String
    Reference Link: https://boto3.amazonaws.com/vl/documentation/s3.html#S3.Client.put_object
    @param s3_client: S3 Client
    @parаm bucket: Bucket name
    @param object_key: Object key for file path on S3
    @param body: the file's text content to be stored
    """

    s3_client.put_object(Bucket=bucket, Key=object_key, Body=body, ContentType='string')


def delete_objects_by_key(s3_resource, bucket, key):
    """
    Delete a S3 object based on the passed key. If the key represnts a directory, it will delete all objects in it.
    @param s3_resource: S3 resource object
    @param bucket: the bucket name
    @param key: the key of a path (directory or object)
    @return:
    """
    bucket = s3_resource.Bucket(bucket)

    # if -not key_endswith(mj")a
    # кеу
    # key

    objs = bucket.objects.filter(Prefix=key)
    objs.delete()


def get_bucket_name(s3_full_path):
    """
    Parse out the s3 bucket паme given a S3 full path name.
    @param s3_full_path: S3 full path. Ex: s3://bucket_name/key1
    @return: the bucket name
    """
    bucket = parse_s3_path(s3_full_path)[0]

    return bucket


def parse_s3_path(s3_full_path):
    """
    Parse the S3 and return the bucket name and the key
    @param s3_full_path: s3 full path
    @return: (bucket name, key) as a tuple
    """
    match = re.match(r's3a?:\/\/(.+?)\/(.+)', s3_full_path)
    return match.group(1), match.group(2)


def get_path_size(s3_resource, bucket, path):
    """
    Get the size of a s3 path. If the path 1s a directory, it will return total size of all objects in the directory.
    @param s3_resource:
    @param bucket:
    @param path:
    @return: Total size in bytes
    """
    my_bucket = s3_resource.Bucket(bucket)
    total_size = 0

    for obj in my_bucket.objects.filter(Prefix=path):
        total_size = total_size + obj.size

    return total_size
