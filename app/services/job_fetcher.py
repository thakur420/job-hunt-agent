import requests
from app.db.database import get_connection

URL = "https://remoteok.com/api"


def fetch_jobs():
    response = requests.get(
        URL,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    response.raise_for_status()

    return response.json()

def save_job(job):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO jobs (
            title,
            company,
            location,
            url,
            description
        )
        VALUES (%s, %s, %s, %s, %s)
        """,
        (
            job.get("position"),
            job.get("company"),
            job.get("location"),
            job.get("url"),
            job.get("description"),
        )
    )

    conn.commit()

    cur.close()
    conn.close()


jobs = fetch_jobs()

for job in jobs[1:]:
    try:
        save_job(job)
    except Exception as e:
        print(e)