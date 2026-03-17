import uuid
from datetime import datetime
from pydantic import BaseModel, Field


class ReviewCreate(BaseModel):
    rating: int = Field(ge=1, le=5)
    comment: str


class ReviewResponse(BaseModel):
    model_config = {"from_attributes": True}

    id: uuid.UUID
    product_id: uuid.UUID
    buyer_id: uuid.UUID
    rating: int
    comment: str
    created_at: datetime


class ReviewSummaryResponse(BaseModel):
    model_config = {"from_attributes": True}

    product_id: uuid.UUID
    summary_text: str
    last_updated: datetime
