import uuid
from fastapi import APIRouter, Depends
from app.reviews import service
from app.reviews.schemas import ReviewCreate, ReviewResponse, ReviewSummaryResponse
from app.config.database import SessionDep
from app.auth.utils import get_current_user, require_role


review_router = APIRouter(prefix="/reviews", tags=["Reviews"])


@review_router.post("/{product_id}", response_model=ReviewResponse, status_code=201)
def create_review(
    product_id: uuid.UUID,
    data: ReviewCreate,
    session: SessionDep,
    current_user: dict = Depends(require_role("buyer"))
):
    return service.create_review(product_id, current_user["id"], data, session)


@review_router.get("/{product_id}", response_model=list[ReviewResponse])
def get_reviews(
    product_id: uuid.UUID,
    session: SessionDep
):
    return service.get_reviews(product_id, session)


@review_router.get("/{product_id}/summary", response_model=ReviewSummaryResponse)
def get_summary(
    product_id: uuid.UUID,
    session: SessionDep
):
    return service.get_or_generate_summary(product_id, session)
