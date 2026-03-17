import uuid
from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel
from typing import Optional



class CategoryCreate(BaseModel):
    name: str
    description: str | None = None


class CategoryResponse(BaseModel):
    model_config = {"from_attributes": True}
    id: uuid.UUID
    name: str
    description: str | None


class ProductCreate(BaseModel):
    category_id: uuid.UUID
    name: str
    description: str
    price: Decimal
    stock: int


class ProductResponse(BaseModel):
    model_config = {"from_attributes": True}
    id: uuid.UUID
    store_id: uuid.UUID
    category_id: uuid.UUID
    name: str
    description: str
    price: Decimal
    stock: int
    is_active: bool
    created_at: datetime

    
class ProductImageResponse(BaseModel):
    model_config = {"from_attributes": True}
    id: uuid.UUID
    product_id: uuid.UUID
    image_url: str
    is_primary: bool