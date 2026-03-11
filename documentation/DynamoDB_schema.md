DynamoDB schema

Create a table called:

job_application_runs

Partition key

job_id (String)

Recommended attributes

job_id

status
Values: UPLOADED, PROCESSING, COMPLETED, FAILED

resume_s3_key

job_description_text

job_title

company_name

resume_text

matched_skills

missing_skills

fit_score

fit_summary

resume_suggestions

cover_letter_s3_key

analysis_json

created_at

updated_at

expires_at ← used for TTL