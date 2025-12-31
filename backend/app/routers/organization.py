from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_current_user, get_db
from app.schemas.organization import OrganizationCreate, OrganizationResponse
from app.crud.organization import create_organization,get_user_organizations
from app.models.user import User

router=APIRouter(prefix="/organizations",tags=["Organizations"])

@router.post("/",response_model=OrganizationResponse)
def create_org(
    data: OrganizationCreate,
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
):
    return create_organization(db,data,current_user.id)

@router.get("/",response_model=list[OrganizationResponse])
def list_orgs(
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
):
    return get_user_organizations(db=db,user_id=current_user.id)
