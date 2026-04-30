# services/service_layer.py

from typing import List
from db import SessionLocal
from models import User
from schemas import UserSchema

class UserService:
    def __init__(self, db_session: SessionLocal):
        self.db_session = db_session

    def get_users(self) -> List[UserSchema]:
        users = self.db_session.query(User).all()
        return [UserSchema(id=user.id, username=user.username, email=user.email) for user in users]

    def get_user(self, user_id: int) -> UserSchema:
        user = self.db_session.query(User).filter(User.id == user_id).first()
        if user is None:
            raise HTTPException(status_code=404, detail="User not found")
        return UserSchema(id=user.id, username=user.username, email=user.email)

    def create_user(self, user: UserSchema) -> UserSchema:
        new_user = User(id=user.id, username=user.username, email=user.email)
        self.db_session.add(new_user)
        self.db_session.commit()
        return user

    def update_user(self, user_id: int, user: UserSchema) -> UserSchema:
        existing_user = self.db_session.query(User).filter(User.id == user_id).first()
        if existing_user is None:
            raise HTTPException(status_code=404, detail="User not found")
        existing_user.username = user.username
        existing_user.email = user.email
        self.db_session.commit()
        return user

    def delete_user(self, user_id: int):
        self.db_session.query(User).filter(User.id == user_id).delete()
        self.db_session.commit()
