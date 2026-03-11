Example API contracts
POST /create-upload

Request:

{
  "filename": "resume.pdf",
  "content_type": "application/pdf"
}

Response:

{
  "job_id": "job_12345",
  "s3_key": "resumes/job_12345/resume.pdf",
  "upload_url": "https://presigned-url"
}
POST /submit-job

Request:

{
  "job_id": "job_12345",
  "resume_s3_key": "resumes/job_12345/resume.pdf",
  "job_description_text": "Looking for an engineer with AWS and CI/CD experience.",
  "job_title": "Software Engineer",
  "company_name": "Example Corp"
}

Response:

{
  "job_id": "job_12345",
  "status": "PROCESSING"
}
GET /result/job_12345

Response:

{
  "job_id": "job_12345",
  "status": "COMPLETED",
  "fit_score": 88,
  "fit_summary": "Strong fit for backend/cloud role with notable security automation experience.",
  "matched_skills": ["AWS", "CI/CD", "API development", "Security automation"],
  "missing_skills": ["Terraform"],
  "resume_suggestions": [
    "Lead with cloud and DevSecOps outcomes",
    "Add scale metrics for API ownership",
    "Add one bullet emphasizing automation impact"
  ],
  "cover_letter_s3_key": "outputs/job_12345/cover-letter.txt"
}