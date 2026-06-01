from app.services.job_fetcher import fetch_jobs

jobs = fetch_jobs()

print(f"Total records: {len(jobs)}")

print(jobs[1])