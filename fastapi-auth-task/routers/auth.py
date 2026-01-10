from fastapi import APIRouter
from sqlmodel import Session, select
from database import engine
from models.user import User
from schemas.user import UserCreate
from utils.security import hash_password, verify_password
from utils.jwt import create_access_token

router= APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/signup")
def signup(user:UserCreate):
    with Session(engine) as session:
        existing=session.exec(
            select(User).where(User.email == user.email)
        ).first()
        if existing:
            return {'error':'User already exist .Please log in'}
        
        new_user=User(
            email=user.email,
            password=hash_password(user.password)
        )
        session.add(new_user)
        session.commit()
        session.refresh(new_user)

        return {"message": "User created"}
    
@router.post("/login")
def login(user:UserCreate):
    with Session(engine) as session:
        db_user=session.exec(
            select(User).where(User.email == user.email).first()
        )
        if not db_user or not verify_password(user.password, db_user.password):
            return {"error": "Invalid credentials"}

        token=create_access_token({"sub": str(db_user.id)})
        return {"access_token": token ,"token_type": "bearer"}