from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

Base = declarative_base()

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key = True)
    title = Column(String)
    company = Column(String)
    skills = Column(String)
    created_at = Column(DateTime, default = datetime.utcnow)

engine = create_engine("sqlite:///jobs.db")
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(engine)
