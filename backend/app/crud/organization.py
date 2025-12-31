from sqlalchemy.orm import Session
from app.models.organization import Organization
from app.models.membership import Membership

def create_organization(db:Session, name:str, user_id:int):
    org=Organization(
        name=name,
        owner_id=user_id
    )
    db.add(org)
    db.commit()
    db.refresh(org)

    membership=Membership(
        user_id=user_id,
        organization_id=org.id,
        role="owner"
    )
    db.add(membership)
    db.commit()
    db.refresh(membership)
    return org  

   
def get_user_organizations(db:Session,user_id:int):
    return db.query(Organization).filter(Organization.owner_id==user_id).all()

