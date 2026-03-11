Lambda functions to create

Use multiple Lambdas rather than one giant Lambda.

1. create_upload

Purpose:

generate pre-signed upload URL

return job_id

tell frontend where to upload

Input:

{
  "filename": "resume.pdf",
  "content_type": "application/pdf"
}

Output:

{
  "job_id": "job_12345",
  "upload_url": "https://...",
  "s3_key": "resumes/job_12345/resume.pdf"
}
2. submit_job

Purpose:

validate request

store initial record in DynamoDB

optionally store job description in S3

invoke analysis Lambda

Input:

{
  "job_id": "job_12345",
  "resume_s3_key": "resumes/job_12345/resume.pdf",
  "job_description_text": "We are looking for...",
  "job_title": "Backend Engineer",
  "company_name": "Acme"
}

Actions:

write item to DynamoDB with status = PROCESSING

invoke analyze_job

3. analyze_job

Purpose:

read resume from S3

extract text

prepare prompt

call Bedrock

parse model response

save results to DynamoDB

save artifacts to S3

This is the core AI function.

Bedrock inference for this flow is typically done through InvokeModel. That action requires the proper Bedrock permission.

4. get_result

Purpose:

return current status/results from DynamoDB

optionally return S3 output locations

Response:

{
  "job_id": "job_12345",
  "status": "COMPLETED",
  "fit_score": 82,
  "fit_summary": "Strong match for backend and cloud responsibilities",
  "matched_skills": ["AWS", "GitHub Actions", "APIs"],
  "missing_skills": ["Terraform"],
  "resume_suggestions": [
    "Add container security achievement near top",
    "Tailor headline toward backend/cloud"
  ],
  "cover_letter_s3_key": "outputs/job_12345/cover-letter.txt"
}
5. cleanup_old_runs

Purpose:

delete stale S3 objects after TTL window

optionally remove orphaned output files

Use EventBridge Scheduler to run this daily. Scheduler supports recurring schedules with cron or rate expressions and configurable retries.