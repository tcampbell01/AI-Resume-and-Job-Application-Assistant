import json
from common.utils import generate_job_id, json_response
from common.s3 import generate_upload_url


def lambda_handler(event, context):
    try:
        body = json.loads(event.get("body") or "{}")
        filename = body["filename"]
        content_type = body.get("content_type", "application/octet-stream")

        job_id = generate_job_id()
        s3_key = f"resumes/{job_id}/{filename}"
        upload_url = generate_upload_url(s3_key, content_type)

        return json_response(
            200, {"job_id": job_id, "s3_key": s3_key, "upload_url": upload_url}
        )
    except Exception as exc:
        return json_response(400, {"error": str(exc)})
