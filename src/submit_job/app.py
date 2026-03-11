import json
import os
import boto3

from common.utils import json_response, utc_now_iso, ttl_epoch
from common.ddb import put_item

lambda_client = boto3.client("lambda")
ANALYZE_JOB_FUNCTION_ARN = os.environ["ANALYZE_JOB_FUNCTION_ARN"]


def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body") or "{}")

        job_id = body["job_id"]
        resume_s3_key = body["resume_s3_key"]
        job_description_text = body["job_description_text"]
        job_title = body.get("job_title", "")
        company_name = body.get("company_name", "")

        now = utc_now_iso()

        item = {
            "job_id": job_id,
            "status": "PROCESSING",
            "resume_s3_key": resume_s3_key,
            "job_description_text": job_description_text,
            "job_title": job_title,
            "company_name": company_name,
            "resume_text": "",
            "fit_score": 0,
            "fit_summary": "",
            "matched_skills": [],
            "missing_skills": [],
            "tailored_resume_s3_key": "",
            "cover_letter_s3_key": "",
            "analysis_s3_key": "",
            "error_message": "",
            "created_at": now,
            "updated_at": now,
            "expires_at": ttl_epoch(30)
        }

        put_item(item)

        lambda_client.invoke(
            FunctionName=ANALYZE_JOB_FUNCTION_ARN,
            InvocationType="Event",
            Payload=json.dumps({"job_id": job_id}).encode("utf-8")
        )

        return json_response(202, {
            "job_id": job_id,
            "status": "PROCESSING"
        })
    except Exception as exc:
        return json_response(400, {"error": str(exc)})
