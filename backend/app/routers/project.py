from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import require_org_owner , get_db
from app.crud.project import create_project, get_projects
from app.models.membership import Membership
from app.dependencies import get_current_user
from app.models.user import User
from app.schemas.project import ProjectCreate,ProjectResponse


router = APIRouter(prefix="/organizations/{org_id}/projects", tags=["Projects"])

@router.post("/", response_model=None)
def create_org_project(
    org_id: int,
    data: ProjectCreate,
    db: Session = Depends(get_db),
    membership: Membership = Depends(require_org_owner(["owner","admin"]))
):
    return create_project(db, data.name, org_id)

@router.get("/", response_model=list[ProjectResponse])
def list_org_projects(
    org_id: int,
    db: Session = Depends(get_db),
    membership: Membership = Depends(require_org_owner(["owner","admin","member"]))
):
    return get_projects(db, org_id)