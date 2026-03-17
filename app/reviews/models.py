import uuid
from datetime import datetime, timezone
from sqlmodel import SQLModel, Field


class Review(SQLModel, table=True):
    __tablename__ = "reviews"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    product_id: uuid.UUID = Field(foreign_key="products.id")
    buyer_id: uuid.UUID = Field(foreign_key="users.id")
    rating: int = Field(ge=1, le=5)   # 1 to 5 stars only
    comment: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ReviewSummary(SQLModel, table=True):
    __tablename__ = "review_summaries"

    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    product_id: uuid.UUID = Field(foreign_key="products.id", unique=True)
    summary_text: str
    last_updated: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
