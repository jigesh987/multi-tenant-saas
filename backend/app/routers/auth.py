from fastapi import APIRouter, Depends,HTTPException,status
from  app.schemas.auth import UserRegister, UserLogin, token
from app.database import SessionLocal
from sqlalchemy.orm import Session
from app.core.security import get_password_hash, verify_password, create_access_token
from app.models.user import User
from app.models.organization import Organization
from app.models.membership import Membership


router=APIRouter(prefix="/auth",tags=["Authentication"])

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/register",status_code=status.HTTP_201_CREATED)
def register(user:UserRegister,db:Session=Depends(get_db)):
    existing_user=db.query(User).filter(User.email==user.email).first()

    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="User already exists")

    new_user=User(
        email=user.email,
        password=get_password_hash(user.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message":"User registered successfully"}

@router.post("/login",response_model=token)
def login(user:UserLogin,db:Session=Depends(get_db)):
    db_user=db.query(User).filter(User.email==user.email).first()

    if not db_user or not verify_password(user.password,db_user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid credentials")

    token=create_access_token(db_user.id)
    return {"access_token":token,"token_type":"bearer"}

