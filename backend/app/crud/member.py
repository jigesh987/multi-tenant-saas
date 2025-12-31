from sqlalchemy.orm import Session
from app.models.membership import Membership
from app.models.user import User


def add_member(
    db:Session,
    org_id:int,
    email:str,
    role:str
):
    user=db.query(User).filter(User.email==email).first()
    if not user:
        return None,"User not found"
    
    existing_membership=db.query(Membership).filter(
        Membership.user_id==user.id,
        Membership.organization_id==org_id
    ).first()
    
    if existing_membership:
        return None,"User is already a member of the organization"
    
    new_membership=Membership(
        user_id=user.id,
        organization_id=org_id,
        role=role
    )
    db.add(new_membership)
    db.commit()
    db.refresh(new_membership)
    return new_membership,None


def list_members(
    db:Session,
    org_id:int
):
    return db.query(Membership).filter(Membership.organization_id==org_id).all()    