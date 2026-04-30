from pydantic import BaseModel
from typing import Optional

class UserSchema(BaseModel):
    id: int
    username: str
    email: str

class ProductSchema(BaseModel):
    id: int
    name: str
    description: Optional[str]
    price: float

class ReviewSchema(BaseModel):
    id: int
    rating: int
    review: str
    product_id: int
    user_id: int
