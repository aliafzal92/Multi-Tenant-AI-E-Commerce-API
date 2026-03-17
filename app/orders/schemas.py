import uuid
from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel
from app.orders.models import OrderStatus



class OrderItemCreate(BaseModel):
    product_id: uuid.UUID
    quantity: int


class OrderCreate(BaseModel):
    items: list[OrderItemCreate]


class OrderItemResponse(BaseModel):
    model_config = {"from_attributes": True}
    id: uuid.UUID
    product_id: uuid.UUID
    quantity: int
    unit_price: Decimal


class OrderResponse(BaseModel):
    model_config = {"from_attributes": True}
    id: uuid.UUID
    buyer_id: uuid.UUID
    status: OrderStatus
    total_price: Decimal
    created_at: datetime
