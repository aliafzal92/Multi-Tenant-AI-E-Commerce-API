import uuid
from datetime import datetime
from pydantic import BaseModel
from app.stores.models import ApplicationStatus



class StoreApplicationCreate(BaseModel):
    store_name: str
    description: str



class StoreApplicationResponse(BaseModel):
    model_config = {"from_attributes": True}

    id: uuid.UUID
    user_id: uuid.UUID
    store_name: str
    description: str
    status: ApplicationStatus
    created_at: datetime



class StoreResponse(BaseModel):
    model_config = {"from_attributes": True}

    id: uuid.UUID
    owner_id: uuid.UUID
    name: str
    description: str
    logo_url: str | None
    is_active: bool
    created_at: datetime
