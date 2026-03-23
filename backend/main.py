from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models.models import Project
from pydantic import BaseModel

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Project Form API")

# Schemas
class ProjectCreate(BaseModel):
    repo_github: str
    branch: str
    cloud_provider: str
    env_file: str
    region: str
    cicd_platform: str

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Endpoints
@app.post("/projects/")
def create_project(project: ProjectCreate, db: Session = Depends(get_db)):
    db_project = Project(**project.dict())
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

@app.get("/projects/")
def list_projects(db: Session = Depends(get_db)):
    return db.query(Project).all()