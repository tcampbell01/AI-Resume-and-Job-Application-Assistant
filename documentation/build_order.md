Here’s the order I’d actually follow.

Week 1

create S3 bucket

create DynamoDB table

enable TTL

create IAM role

verify Bedrock access

Week 2

build create_upload

build submit_job

build get_result

connect API Gateway

Week 3

build analyze_job

implement text extraction

implement Bedrock prompt + parsing

save outputs to DynamoDB/S3

Week 4

add EventBridge Scheduler cleanup

improve error handling

test multiple job descriptions against the same resume

document architecture