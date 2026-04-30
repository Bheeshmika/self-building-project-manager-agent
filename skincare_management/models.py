from db import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    skincare_routine = relationship("SkincareRoutine", back_populates="user")

class SkincareRoutine(Base):
    __tablename__ = "skincare_routines"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship("User", back_populates="skincare_routine")
    products = relationship("Product", back_populates="routine")

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    routine_id = Column(Integer, ForeignKey("skincare_routines.id"))
    routine = relationship("SkincareRoutine", back_populates="products")
