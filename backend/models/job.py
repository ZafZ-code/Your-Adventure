"""
The job.py file :
# The story takes a bit of time to generate from the LLM 
# The flow will be as follows : 
# When the user sends a request to generate a story it won't 
# be created instantly, So a job is going to represent the entend 
# to generate a story ("Pending", "In Progress", ...)

# The workflow : 
    frontend -> jobs 
    backend -> job 

    frontend -> ask if job is done
    backend -> report status of job

    if job is done, backend -> generate story and send it to the frontend
"""


from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func 
from db.database import Base 

class StoryJob(Base):
    __tablename__ ="story_jobs"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(String, index=True, unique=True)
    session_id = Column(String, index=True)
    theme = Column(String)
    status = Column(String)
    story_id = Column(Integer, nullable=True)
    error = Column(String, nullable= True)
    created_at = Column(DateTime(timezone=True), server_default = func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)

