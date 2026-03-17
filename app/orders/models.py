import uuid
from datetime import datetime, timezone
from sqlmodel import SQLModel, Field
from decimal import Decimal
from enum import Enum




class OrderStatus(str, Enum):
    pending   = "pending"
    confirmed = "confirmed"
    shipped   = "shipped"
    delivered = "delivered"
    cancelled = "cancelled"   


class Order(SQLModel, table=True):
    __tablename__ = "orders"
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    buyer_id: uuid.UUID = Field(foreign_key="users.id")
    status: OrderStatus = Field(default=OrderStatus.pending)
    total_price: Decimal = Field(max_digits=10, decimal_places=2)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class OrderItem(SQLModel, table=True):
    __tablename__ = "order_items"
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    order_id: uuid.UUID = Field(foreign_key="orders.id")
    product_id: uuid.UUID = Field(foreign_key="products.id")
    quantity: int
    unit_price: Decimal = Field(max_digits=10, decimal_places=2)  