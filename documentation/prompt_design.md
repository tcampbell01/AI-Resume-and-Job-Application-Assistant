Prompt design for the AI agent

Do not send a vague prompt. Use a structured one.

System-style instructions

Tell the model to act like a job application analyst and return JSON only.

Example prompt structure
You are an AI job application assistant.

Your task:
1. Analyze the resume.
2. Analyze the job description.
3. Identify strongest matches.
4. Identify missing or weak areas.
5. Suggest 5 concrete resume improvements.
6. Draft a concise cover letter.

Return valid JSON with this schema:
{
  "fit_score": number,
  "fit_summary": string,
  "matched_skills": [string],
  "missing_skills": [string],
  "resume_suggestions": [string],
  "cover_letter": string
}

Resume:
{{resume_text}}

Job Description:
{{job_description_text}}
Important implementation note

Have the Lambda validate the JSON before saving it. Do not trust model output blindly.