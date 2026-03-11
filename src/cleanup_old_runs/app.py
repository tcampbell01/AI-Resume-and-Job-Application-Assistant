def lambda_handler(event, context):
    # Placeholder for future cleanup logic.
    # DynamoDB TTL will remove expired records automatically.
    # Later you can add S3 cleanup for old output files here.
    return {
        "statusCode": 200,
        "body": "cleanup complete"
    }