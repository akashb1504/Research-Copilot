import boto3
from config import (
    AWS_ACCESS_KEY_ID,
    AWS_SECRET_ACCESS_KEY,
    AWS_REGION,
    S3_BUCKET_NAME
)


s3_client = boto3.client(
    "s3",
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
    region_name=AWS_REGION
)


def upload_text(
    content: str,
    key: str
):
    s3_client.put_object(
        Bucket=S3_BUCKET_NAME,
        Key=key,
        Body=content.encode("utf-8")
    )

    return key