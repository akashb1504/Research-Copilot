import boto3

from config import (
    AWS_ACCESS_KEY_ID,
    AWS_SECRET_ACCESS_KEY,
    AWS_REGION,
    DYNAMODB_TABLE_NAME
)


dynamodb = boto3.resource(
    "dynamodb",
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
    region_name=AWS_REGION
)

table = dynamodb.Table(
    DYNAMODB_TABLE_NAME
)


def save_session(
    session_id,
    topic,
    plan,
    source_urls,
    report_key,
    revised_report_key
):

    table.put_item(
        Item={
            "session_id": session_id,
            "topic": topic,
            "plan": plan,
            "source_urls": source_urls,
            "report_s3_key": report_key,
            "revised_report_s3_key":
                revised_report_key
        }
    )