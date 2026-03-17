from pydantic import BaseModel , EmailStr
from datetime import datetime
import uuid
from app.users.models import UserRole


class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    

class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    model_config = {"from_attributes": True}
    
    id: uuid.UUID
    name: str
    email: EmailStr
    role: UserRole
    is_active: bool
    created_at: datetime