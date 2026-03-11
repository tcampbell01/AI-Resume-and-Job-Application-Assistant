import json
import boto3

from common.config import BEDROCK_MODEL_ID
from common.ddb import get_item, update_item
from common.prompts import build_analysis_prompt
from common.s3 import read_bytes_object, write_text_object
from common.text_extract import extract_resume_text
from common.utils import utc_now_iso

bedrock = boto3.client("bedrock-runtime")


def _invoke_bedrock(prompt: str) -> dict:
    request_body = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 1200,
        "temperature": 0.2,
        "messages": [
            {
                "role": "user",
                "content": [{"type": "text", "text": prompt}],
            }
        ],
    }

    response = bedrock.invoke_model(
        modelId=BEDROCK_MODEL_ID,
        body=json.dumps(request_body),
        contentType="application/json",
        accept="application/json",
    )

    payload = json.loads(response["body"].read())
    text = payload["content"][0]["text"]
    return json.loads(text)


def lambda_handler(event, context):
    job_id = event["job_id"]
    item = get_item(job_id)

    if not item:
        raise ValueError(f"Job not found: {job_id}")

    try:
        resume_key = item["resume_s3_key"]
        resume_bytes = read_bytes_object(resume_key)
        resume_text = extract_resume_text(resume_key, resume_bytes)
        resume_text = resume_text[:15000]

        prompt = build_analysis_prompt(
            resume_text=resume_text,
            job_description_text=item["job_description_text"],
        )

        result = _invoke_bedrock(prompt)

        analysis_key = f"outputs/{job_id}/analysis.json"
        cover_letter_key = f"outputs/{job_id}/cover-letter.txt"
        tailored_resume_key = f"outputs/{job_id}/tailored-resume.txt"

        write_text_object(analysis_key, json.dumps(result, indent=2), "application/json")
        write_text_object(cover_letter_key, result["cover_letter"], "text/plain")
        write_text_object(tailored_resume_key, result["tailored_resume"], "text/plain")

        update_item(
            job_id=job_id,
            update_expression=(
                "SET #s = :status, updated_at = :updated_at, "
                "resume_text = :resume_text, fit_score = :fit_score, "
                "fit_summary = :fit_summary, matched_skills = :matched_skills, "
                "missing_skills = :missing_skills, "
                "tailored_resume_s3_key = :tailored_resume_s3_key, "
                "cover_letter_s3_key = :cover_letter_s3_key, "
                "analysis_s3_key = :analysis_s3_key"
            ),
            expr_names={"#s": "status"},
            expr_values={
                ":status": "COMPLETED",
                ":updated_at": utc_now_iso(),
                ":resume_text": resume_text,
                ":fit_score": result["fit_score"],
                ":fit_summary": result["fit_summary"],
                ":matched_skills": result["matched_skills"],
                ":missing_skills": result["missing_skills"],
                ":tailored_resume_s3_key": tailored_resume_key,
                ":cover_letter_s3_key": cover_letter_key,
                ":analysis_s3_key": analysis_key,
            },
        )

    except Exception as exc:
        update_item(
            job_id=job_id,
            update_expression="SET #s = :status, updated_at = :updated_at, error_message = :error_message",
            expr_names={"#s": "status"},
            expr_values={
                ":status": "FAILED",
                ":updated_at": utc_now_iso(),
                ":error_message": str(exc),
            },
        )
        raise