import requests
import json


def match_resume(resume_text, job_description):

    prompt = f"""
You are an AI recruiter.

Compare the candidate's resume against the job description.

Scoring Rules:
- Count how many required skills appear in both resume and job description.
- Match Score = (matched skills / required skills) * 100.
- Be generous with exact matches.
- Return ONLY JSON.

Resume:
{resume_text}

Job Description:
{job_description}

Output format:

{{
    "match_score": number,
    "strengths": [],
    "missing_skills": [],
    "recommendation": ""
}}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2",
            "prompt": prompt,
            "stream": False
        }
    )

    result = response.json()["response"]

    return result