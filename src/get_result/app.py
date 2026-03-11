from common.ddb import get_item
from common.utils import json_response


def lambda_handler(event, context):
    try:
        job_id = event["pathParameters"]["job_id"]

        item = get_item(job_id)

        if not item:
            return json_response(404, {
                "error": "Job not found"
            })

        response = {
            "job_id": item["job_id"],
            "status": item["status"],
            "fit_score": item.get("fit_score"),
            "fit_summary": item.get("fit_summary"),
            "matched_skills": item.get("matched_skills"),
            "missing_skills": item.get("missing_skills"),
            "tailored_resume_s3_key": item.get("tailored_resume_s3_key"),
            "cover_letter_s3_key": item.get("cover_letter_s3_key"),
            "analysis_s3_key": item.get("analysis_s3_key"),
            "created_at": item.get("created_at"),
            "updated_at": item.get("updated_at")
        }

        return json_response(200, response)

    except Exception as exc:
        return json_response(400, {
            "error": str(exc)
        })