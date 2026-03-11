S3 layout

Create one bucket, for example:

ai-job-assistant-dev

Use prefixes like:

resumes/
job-descriptions/
outputs/
logs/

Recommended structure:

resumes/{job_id}/resume.pdf
job-descriptions/{job_id}/job.txt
outputs/{job_id}/analysis.json
outputs/{job_id}/cover-letter.txt