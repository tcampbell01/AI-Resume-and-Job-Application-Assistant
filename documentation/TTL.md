Enable DynamoDB TTL on expires_at. DynamoDB TTL deletes expired items automatically, typically within a few days of expiration, and TTL is enabled on a specific attribute.

```
{
  "job_id": "job_12345",
  "status": "COMPLETED",
  "resume_s3_key": "resumes/job_12345/resume.pdf",
  "job_description_text": "We are looking for a backend engineer...",
  "job_title": "Software Engineer",
  "company_name": "Example Corp",
  "resume_text": "Teresa Campbell ...",
  "matched_skills": ["AWS", "CI/CD", "APIs"],
  "missing_skills": ["Kubernetes", "Terraform"],
  "fit_score": 82,
  "fit_summary": "Strong backend and cloud fit...",
  "resume_suggestions": [
    "Move AWS and security automation higher",
    "Add measurable API reliability outcome"
  ],
  "cover_letter_s3_key": "outputs/job_12345/cover-letter.txt",
  "created_at": "2026-03-11T14:00:00Z",
  "updated_at": "2026-03-11T14:02:00Z",
  "expires_at": 1771000800
}
```

