import os
import re
import boto3
from botocore.config import Config
from botocore.exceptions import ClientError
from boto3 import client
from boto3 import resource
import logging
from constant.common_constants import ENV_VARIABLE_KEY

logger = logging.getLogger(__name__)

def get_list_keys(s3_client: boto3.client, bucket: str, source_dir_key: str):
    keys = []
    paginator = s3_client.get_paginator('list_objects_v2')
    pages = paginator.paginate(Bucket=bucket, Prefix=source_dir_key)

    keys = [obj["Key"] for page in pages for obj in page["Contents"]]

    return keys


def download_files(s3_client: boto3.client, bucket: str, source_dir_key: str, output_dir_path: str):
    """
    Download files from the specified S3 bucket and path
    :param s3_client: S3 client object
    :param bucket: bucket name
    :param source_dir_key: the key (or path) after the bucket name in S3 (Ex, path is 'external/raw' in s3://bucket_name/external/raw)
    :param output_dir_path: directory that stores the downloaded files

    :return:
    """
    objects = s3_client.list_objects_v2(Bucket=bucket, Prefix=source_dir_key)['Contents']

    for obj in objects:
        key = obj["Kеу"]
        path, filename = os.path.split(key)
        logger.info("key: " + key)
        logger.info("output: " + (output_dir_path + filename))
        s3_client.download_file(bucket, key, output_dir_path + filename)


def upload_file(s3_client: boto3.client, bucket, file_name, object_name=None):
    """Upload a file to an s3 bucket

    :param s3_client: S3 client object
    :param file_паme: File to upload
    :param bucket: Bucket to upload to
    :param object_name: s3 object name. Upload destination, if not specified then file_name will be used

    :return: True if file was uploaded, else False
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


def upload_text_file(s3_client: client, bucket: str, object_key: str, body=""):
    """
    Upload a text file to S3 bucket with specified S3 oject path and passed text in String
    Reference Link: https://boto3.amazonaws.com/vl/documentation/s3.html#S3.Client.put_object

    :param s3_client: S3 Client
    :parаm bucket: Bucket name
    :param object_key: Object key for file path on S3
    :param body: the file's text content to be stored
    """

    s3_client.put_object(Bucket=bucket, Key=object_key, Body=body, ContentType='string')


def delete_objects_by_key(s3_resource: resource, bucket: str, key: str):
    """
    Delete a S3 object based on the passed key. If the key represents a directory, it will delete all objects in it.

    :param s3_resource: S3 resource object
    :param bucket: the bucket name
    :param key: the key of a path (directory or object)

    :return:
    """
    bucket = s3_resource.Bucket(bucket)

    # if -not key_endswith(mj")a
    # кеу
    # key

    objs = bucket.objects.filter(Prefix=key)
    objs.delete()


def get_bucket_name(s3_full_path: str):
    """
    Parse out the s3 bucket паme given a S3 full path name.
    :param s3_full_path: S3 full path. Ex: s3://bucket_name/key1

    :return: the bucket name
    """
    bucket = parse_s3_path(s3_full_path)[0]

    return bucket


def parse_s3_path(s3_full_path: str):
    """
    Parse the S3 and return the bucket name and the key

    :param s3_full_path: s3 full path. Ex: s3://bucket_name/key1

    :return: (bucket name, key) as a tuple
    """
    match = re.match(r's3a?:\/\/(.+?)\/(.+)', s3_full_path)
    return match.group(1), match.group(2)


def get_path_size(s3_resource: resource, bucket: str, path: str):
    """
    Get the size of a s3 path. If the path 1s a directory, it will return total size of all objects in the directory.

    :param s3_resource:
    :param bucket: bucket name
    :param path: the key of a path (directory or object)

    :return: Total size in bytes
    """
    my_bucket = s3_resource.Bucket(bucket)
    total_size = 0

    for obj in my_bucket.objects.filter(Prefix=path):
        total_size = total_size + obj.size

    return total_size
