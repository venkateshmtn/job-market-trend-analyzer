from database.db_setup import SessionLocal, Job

def save_jobs(jobs):
    session = SessionLocal()

    for job in jobs:
        db_job = Job(
            title = job["title"],
            company = job["company"],
            skills = ",".join(job["skills"])
        )
        session.add(db_job)

    session.commit()
    session.close()