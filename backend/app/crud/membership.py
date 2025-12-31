from sqlalchemy.orm import Session
from app.models.membership import Membership

def get_membership(
    db:Session,
    user_id:int,
    organization_id:int
):
    return (
        db.query(Membership)
        .filter(
            Membership.user_id==user_id,
            Membership.organization_id==organization_id
        )
        .first()
    )

