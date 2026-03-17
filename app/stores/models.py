import uuid
from datetime import datetime, timezone
from sqlmodel import SQLModel, Field
from enum import Enum


class ApplicationStatus(str, Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"


class StoreApplication(SQLModel, table=True):
    __tablename__ = "store_applications"
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="users.id")
    store_name: str
    description: str
    status: ApplicationStatus = Field(default=ApplicationStatus.pending)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

    

class Store(SQLModel, table=True):
    __tablename__ = "stores"
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    owner_id: uuid.UUID = Field(foreign_key="users.id")
    name: str
    description: str
    logo_url: str | None = Field(default=None)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))