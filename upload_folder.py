#!/usr/bin/env python3
"""
upload_folder.py — Recursively upload a local folder to S3, preserving paths.
Requires s3:PutObject and (optionally) s3:ListBucket.
"""
import argparse
import os
import sys
import mimetypes
import boto3
from botocore.exceptions import ClientError

def upload_folder(bucket_name, folder_path, s3_client=None):
    """Upload a folder to an S3 bucket

    :param bucket_name: Bucket to upload to
    :param folder_path: Local folder path to upload
    :param s3_client: Boto3 S3 client (optional)
    :return: True if folder uploaded, else False
    """
    if s3_client is None:
        s3_client = boto3.client('s3')

    folder_path = os.path.abspath(folder_path)
    for root, dirs, files in os.walk(folder_path):
        for filename in files:
            local_path = os.path.join(root, filename)
            relative_path = os.path.relpath(local_path, folder_path)
            s3_path = relative_path.replace(os.sep, '/')

            content_type, _ = mimetypes.guess_type(local_path)
            extra_args = {'ContentType': content_type} if content_type else {}

            try:
                s3_client.upload_file(local_path, bucket_name, s3_path, ExtraArgs=extra_args)
                print(f'Uploaded {local_path} to s3://{bucket_name}/{s3_path}')
            except ClientError as e:
                print(f'Failed to upload {local_path}: {e}')
                return False
    return True

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Upload a folder to an S3 bucket.')
    parser.add_argument('bucket_name', help='The name of the bucket to upload to.')
    parser.add_argument('folder_path', help='The local folder path to upload.')

    args = parser.parse_args()

    success = upload_folder(args.bucket_name, args.folder_path)
    if success:
        print(f'Folder {args.folder_path} uploaded successfully to {args.bucket_name}.')
    else:
        print(f'Failed to upload folder {args.folder_path} to {args.bucket_name}.')
        sys.exit(1)
    sys.exit(0)