import boto3
from datetime import datetime, timezone, timedelta

s3=boto3.client('s3')
bucket="s3-cleanup-demo-herovired"

def lambda_handler(event,context):

    objects=s3.list_objects_v2(Bucket=bucket)

    for obj in objects.get('Contents',[]):

        age=datetime.now(timezone.utc)-obj['LastModified']

        if age>timedelta(days=30):

            s3.delete_object(Bucket=bucket,Key=obj['Key'])
            print("Deleted",obj['Key'])
