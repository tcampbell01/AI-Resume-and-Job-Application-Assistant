import boto3
from common.config import BUCKET_NAME

s3_client = boto3.client("s3")


def generate_upload_url(key: str, content_type: str, expires_in: int = 900) -> str:
    return s3_client.generate_presigned_url(
        "put_object",
        Params={
            "Bucket": BUCKET_NAME,
            "Key": key,
            "ContentType": content_type
        },
        ExpiresIn=expires_in
    )


def read_bytes_object(key: str) -> bytes:
    response = s3_client.get_object(Bucket=BUCKET_NAME, Key=key)
    return response["Body"].read()


def write_text_object(key: str, text: str, content_type: str = "text/plain") -> None:
    s3_client.put_object(
        Bucket=BUCKET_NAME,
        Key=key,
        Body=text.encode("utf-8"),
        ContentType=content_type
    )