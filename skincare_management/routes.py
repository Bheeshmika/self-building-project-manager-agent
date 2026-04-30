from fastapi import APIRouter, Depends, HTTPException
from db import SessionLocal
from models import User
from schemas import UserSchema
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/users/", response_model=List[UserSchema])
async def read_users(db: SessionLocal = Depends(get_db)):
    return db.query(User).all()

@router.get("/users/{user_id}", response_model=UserSchema)
async def read_user(user_id: int, db: SessionLocal = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id).first()
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

@router.post("/users/", response_model=UserSchema)
async def create_user(user: UserSchema, db: SessionLocal = Depends(get_db)):
    db_user = User(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.put("/users/{user_id}", response_model=UserSchema)
async def update_user(user_id: int, user: UserSchema, db: SessionLocal = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    db_user.update(user.dict())
    db.commit()
    return db_user.first()

@router.delete("/users/{user_id}")
async def delete_user(user_id: int, db: SessionLocal = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    db_user.delete()
    db.commit()
    return {"message": "User deleted"}
