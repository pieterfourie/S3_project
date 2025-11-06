#!/usr/bin/env python3
"""
destroy_bucket.py — Empty and delete an S3 bucket (handles versioned buckets).
Requires s3:ListBucket, s3:DeleteObject, s3:DeleteObjectVersion, s3:DeleteBucket.
"""
import argparse
import sys
import boto3
from botocore.exceptions import ClientError

def destroy_bucket(bucket_name, s3_client=None):
    """Empty and delete an S3 bucket

    :param bucket_name: Bucket to delete
    :param s3_client: Boto3 S3 client (optional)
    :return: True if bucket deleted, else False
    """
    if s3_client is None:
        s3_client = boto3.client('s3')

    try:
        # Check if the bucket is versioned
        versioning = s3_client.get_bucket_versioning(Bucket=bucket_name)
        is_versioned = versioning.get('Status') == 'Enabled'

        if is_versioned:
            # Delete all versions of all objects
            paginator = s3_client.get_paginator('list_object_versions')
            for page in paginator.paginate(Bucket=bucket_name):
                versions = page.get('Versions', []) + page.get('DeleteMarkers', [])
                for version in versions:
                    s3_client.delete_object(
                        Bucket=bucket_name,
                        Key=version['Key'],
                        VersionId=version['VersionId']
                    )
        else:
            # Delete all objects
            paginator = s3_client.get_paginator('list_objects_v2')
            for page in paginator.paginate(Bucket=bucket_name):
                for obj in page.get('Contents', []):
                    s3_client.delete_object(Bucket=bucket_name, Key=obj['Key'])

        # Finally, delete the bucket
        s3_client.delete_bucket(Bucket=bucket_name)
    except ClientError as e:
        print(e)
        return False
    return True

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Empty and delete an S3 bucket.')
    parser.add_argument('bucket_name', help='The name of the bucket to delete.')

    args = parser.parse_args()

    success = destroy_bucket(args.bucket_name)
    if success:
        print(f'Bucket {args.bucket_name} deleted successfully.')
    else:
        print(f'Failed to delete bucket {args.bucket_name}.')
        sys.exit(1)
    sys.exit(0)
    