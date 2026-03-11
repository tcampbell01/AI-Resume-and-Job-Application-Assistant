import boto3
from common.config import TABLE_NAME

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(TABLE_NAME)


def put_item(item: dict) -> None:
    table.put_item(Item=item)


def get_item(job_id: str) -> dict | None:
    response = table.get_item(Key={"job_id": job_id})
    return response.get("Item")


def update_item(
    job_id: str,
    update_expression: str,
    expr_values: dict,
    expr_names: dict | None = None
) -> None:
    kwargs = {
        "Key": {"job_id": job_id},
        "UpdateExpression": update_expression,
        "ExpressionAttributeValues": expr_values
    }
    if expr_names:
        kwargs["ExpressionAttributeNames"] = expr_names
    table.update_item(**kwargs)