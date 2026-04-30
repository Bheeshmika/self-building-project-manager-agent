# utils.py
import logging
from typing import Dict, List
from fastapi import HTTPException
from db import SessionLocal

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def validate_email(email: str) -> bool:
    """Validate email address."""
    import re
    email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return bool(re.match(email_regex, email))

def validate_username(username: str) -> bool:
    """Validate username."""
    return len(username) >= 3 and len(username) <= 32

def get_user(db: SessionLocal, user_id: int) -> Dict:
    """Get user by ID."""
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

def get_users(db: SessionLocal) -> List[Dict]:
    """Get all users."""
    return db.query(models.User).all()
