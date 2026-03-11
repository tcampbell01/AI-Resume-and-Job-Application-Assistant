Step-by-step implementation checklist
Phase 1: create the AWS foundation
Step 1: create an S3 bucket

Create a bucket for:

resumes

job descriptions

generated outputs

Step 2: create the DynamoDB table

Create:

table name: job_application_runs

partition key: job_id (String)

Step 3: enable TTL

Enable TTL on the expires_at attribute. TTL activation can take time to propagate across partitions.

Step 4: confirm Bedrock access

In Bedrock:

make sure your region supports the model you want

enable model access if required

confirm your Lambda role can invoke the model

Bedrock model inference is region/account dependent and uses the Bedrock runtime APIs.

Step 5: create IAM roles

You’ll need:

Lambda execution role

permissions for:

S3 read/write

DynamoDB read/write

Bedrock invoke

CloudWatch logs

For Scheduler later, you’ll also need a service execution role. EventBridge Scheduler setup requires IAM permissions and a service execution role for targets.

Phase 2: build the API layer
Step 6: create Lambda create_upload

Responsibilities:

generate job_id

build S3 key

return pre-signed URL

Step 7: create Lambda submit_job

Responsibilities:

validate request

write initial DynamoDB record

invoke analyze_job

Step 8: create Lambda get_result

Responsibilities:

fetch record by job_id

return JSON response

Step 9: create API Gateway routes

Create:

POST /create-upload

POST /submit-job

GET /result/{job_id}

Use Lambda proxy integration for each route. API Gateway supports this pattern for HTTP APIs and REST APIs.

Phase 3: build the analysis engine
Step 10: create Lambda analyze_job

Responsibilities:

download the uploaded resume from S3

extract text

combine with job description text

call Bedrock

parse JSON response

store outputs

Step 11: implement text extraction

For MVP:

support .txt

support simple .pdf

optionally support .docx

For a cheap first version, use Python libraries in Lambda. Add Textract only if parsing quality becomes a real problem.

Step 12: call Bedrock

Inside analyze_job:

prepare the prompt

call InvokeModel

capture response

parse JSON

If you later want streaming responses, Bedrock also has InvokeModelWithResponseStream, but you do not need that for MVP.

Step 13: save structured outputs

Write to DynamoDB:

fit score

summary

skill lists

suggestions

status

Save to S3:

analysis.json

cover-letter.txt

Step 14: add robust error handling

On failure:

set status = FAILED

store error message

log to CloudWatch