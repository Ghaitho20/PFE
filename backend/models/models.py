from sqlalchemy import Column, Integer, String, Text
from database import Base

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    repo_github = Column(String, nullable=False)
    branch = Column(String)
    cloud_provider = Column(String)
    env_file = Column(Text)
    region = Column(String)
    cicd_platform = Column(String)