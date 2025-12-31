from fastapi import Depends,HTTPException,status
from jose import jwt,JWTError
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer
from app.database import SessionLocal
from app.models.user import User
from app.core.security import SECRET_KEY,ALGORITHM
from app.models.membership import Membership
from app.crud.membership import get_membership



oauth2_scheme=OAuth2PasswordBearer(tokenUrl="auth/login")   


def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db))->User:
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        user_id=payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid authentication credentials")
        user=db.query(User).filter(User.id==user_id).first()
        if user is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="User not found")
        return user
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid authentication credentials")
    return user

def require_org_membership(
    org_id:int,
    db:Session,
    user:User
) -> Membership:
    membership=get_membership(db,user.id,org_id)
    
    if not membership:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="User is not a member of this organization")
    return membership


def require_org_owner(
    require_role:list[str]):
    def role_checker(
        org_id: int,
        user:User=Depends(get_current_user),
        db:Session=Depends(get_db)
    )->Membership:
        membership=require_org_membership(org_id,db,user)
       
        if not membership:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User is not a member of this organization"
            )
        if membership.role not in require_role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User is not authorized to perform this action"
            )
        return membership
    return role_checker
