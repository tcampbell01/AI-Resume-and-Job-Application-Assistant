Endpoints
POST /create-upload

Returns a pre-signed S3 upload target or accepts metadata for upload initiation.

POST /submit-job

Starts analysis using:

resume_s3_key

job_description_text

optional job_title

optional company_name

GET /result/{job_id}

Returns:

processing status

fit summary

skill match results

generated artifacts

Optional later

POST /regenerate-cover-letter

POST /schedule-followup

GET /history

API Gateway’s Lambda proxy integration is a good fit here because the Lambda function receives the full request context and returns the HTTP response.