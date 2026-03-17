import uuid
from datetime import datetime, timezone
from sqlmodel import SQLModel, Field
from decimal import Decimal


class Category(SQLModel, table=True):
    __tablename__ = "categories"
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    name: str = Field(unique=True)
    description: str | None = Field(default=None)


class Product(SQLModel, table=True):
    __tablename__ = "products"
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    store_id: uuid.UUID = Field(foreign_key="stores.id")
    category_id: uuid.UUID = Field(foreign_key="categories.id")
    name: str
    description: str
    price: Decimal = Field(max_digits=10, decimal_places=2)
    stock: int = Field(default=0)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ProductImage(SQLModel, table=True):
    __tablename__ = "product_images"
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    product_id: uuid.UUID = Field(foreign_key="products.id")
    image_url: str
    is_primary: bool = Field(default=False)