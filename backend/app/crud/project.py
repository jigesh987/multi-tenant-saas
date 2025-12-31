from sqlalchemy.orm import Session
from app.models.project import Project


def create_project(db:Session, name:str, organization_id:int):
    project=Project(
        name=name,
        organization_id=organization_id
    )
    db.add(project)
    db.commit()
    db.refresh(project)
    return project

def get_projects(
    db:Session,
    organization_id
):
    return db.query(Project).filter(Project.organization_id==organization_id).all()
