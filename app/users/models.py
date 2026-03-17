from sqlmodel import SQLModel, Field
import uuid
from datetime import datetime, timezone
from enum import Enum

class UserRole(str, Enum):
    admin = "admin"
    store_owner = "store_owner"
    buyer = "buyer"


class User(SQLModel, table = True):

    __tablename__ = "users"

    id : uuid.UUID = Field(default_factory=uuid.uuid4 , primary_key=True)
    name: str
    email: str = Field(unique=True, index=True)
    password_hash: str
    role: UserRole = Field(default= UserRole.buyer)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    
