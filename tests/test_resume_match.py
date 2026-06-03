from app.services.resume_matcher import match_resume


resume = """
Python
FastAPI
PostgreSQL
Docker
Linux
"""

job_description = """
Looking for an AI Engineer with:
Python,
FastAPI,
PostgreSQL,
PyTorch,
Machine Learning
"""

result = match_resume(
    resume,
    job_description
)

print(result)