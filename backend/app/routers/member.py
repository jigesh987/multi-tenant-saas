from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.dependencies import get_db, require_org_owner
from app.schemas.member import AddMemberRequest, MemberResponse
from app.crud.member import add_member, list_members
from app.models.membership import Membership

router = APIRouter(
    prefix="/organizations/{org_id}/members",
    tags=["Members"]
)


@router.post("/", response_model=MemberResponse)
def add_org_member(
    org_id:int,
    data:AddMemberRequest,
    db:Session=Depends(get_db),
    membership:Membership=Depends(require_org_owner(["owner","admin"]))
):
    if data.role not in ["member", "admin"]:
       raise HTTPException(
           status_code=400,
           detail="Invalid role. Must be 'member' or 'admin'."
       )
       
    new_member, error = add_member(
        db,org_id,data.email,data.role)
    
    if error=="User not found":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=error
        )
    
    if error=="User is already a member of the organization":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=error
        )
    return new_member


@router.get("/", response_model=list[MemberResponse])
def list_org_members(
    org_id:int,
    db:Session=Depends(get_db),
    membership:Membership=Depends(require_org_owner(["owner","admin","member"]))
):
    return list_members(db, org_id)