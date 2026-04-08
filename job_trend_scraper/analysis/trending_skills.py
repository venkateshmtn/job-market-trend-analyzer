from database.db_setup import SessionLocal, Job
from collections import Counter
from datetime import datetime, timedelta

def get_top_skills():
    session = SessionLocal()

    last_30_days = datetime.utcnow()-timedelta(days=30)
    jobs = session.query(Job).filter(Job.created_at >= last_30_days).all()

    all_skills =[]

    for job in jobs:
        if job.skills:
            all_skills.extend(job.skills.split(","))

    skill_counts = Counter(all_skills)

    top_skills = skill_counts.most_common(5)

    session.close()

    return top_skills

if __name__ == "__main__":
    print(get_top_skills())
