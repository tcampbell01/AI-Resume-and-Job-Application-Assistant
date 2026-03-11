def build_analysis_prompt(resume_text: str, job_description_text: str) -> str:
    return f"""
You are an expert technical recruiter and resume writer.

Your task:
1. Evaluate how well the candidate fits the job.
2. Identify strengths and likely gaps.
3. Rewrite the candidate's resume so it is better tailored to the job description.
4. Write a concise tailored cover letter.

Return valid JSON only with this exact schema:
{{
  "fit_score": 0,
  "fit_summary": "",
  "matched_skills": [],
  "missing_skills": [],
  "tailored_resume": "",
  "cover_letter": ""
}}

Rules:
- fit_score must be an integer from 0 to 100
- matched_skills and missing_skills should be short strings
- tailored_resume must be a complete rewritten resume in clean professional plain text
- do not invent experience the candidate does not have
- strengthen wording, ordering, and emphasis based only on the candidate's real background
- cover_letter should be concise and professional

Candidate Resume:
{resume_text}

Job Description:
{job_description_text}
""".strip()