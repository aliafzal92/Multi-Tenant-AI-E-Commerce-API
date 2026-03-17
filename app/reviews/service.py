import os
import uuid
from datetime import datetime, timezone
from dotenv import load_dotenv
from fastapi import HTTPException
from sqlmodel import Session, select
from google import genai
from app.reviews.models import Review, ReviewSummary
from app.reviews.schemas import ReviewCreate
from app.orders.models import Order, OrderItem

load_dotenv()

client = genai.Client()


def create_review(product_id: uuid.UUID, buyer_id: str, data: ReviewCreate, session: Session) -> Review:

    purchased = session.exec(
        select(OrderItem)
        .join(Order, Order.id == OrderItem.order_id)
        .where(OrderItem.product_id == product_id)
        .where(Order.buyer_id == buyer_id)
    ).first()

    if not purchased:
        raise HTTPException(status_code=403, detail="You can only review products you have purchased")

    existing = session.exec(
        select(Review)
        .where(Review.product_id == product_id)
        .where(Review.buyer_id == buyer_id)
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="You have already reviewed this product")

    review = Review(
        product_id=product_id,
        buyer_id=buyer_id,
        rating=data.rating,
        comment=data.comment
    )
    session.add(review)

    old_summary = session.exec(
        select(ReviewSummary).where(ReviewSummary.product_id == product_id)
    ).first()
    if old_summary:
        session.delete(old_summary)

    session.commit()
    session.refresh(review)
    return review


def get_reviews(product_id: uuid.UUID, session: Session) -> list[Review]:
    return session.exec(
        select(Review).where(Review.product_id == product_id)
    ).all()


def get_or_generate_summary(product_id: uuid.UUID, session: Session) -> ReviewSummary:

    existing = session.exec(
        select(ReviewSummary).where(ReviewSummary.product_id == product_id)
    ).first()

    if existing:
        return existing

    
    reviews = session.exec(
        select(Review).where(Review.product_id == product_id)
    ).all()

    if not reviews:
        raise HTTPException(status_code=404, detail="No reviews found for this product")

    
    review_text = "\n".join(
        [f"Rating: {r.rating}/5 - {r.comment}" for r in reviews]
    )
    prompt = f"""You are a review summarizer for an e-commerce platform.
Summarize these product reviews in 2-3 sentences. Be concise and highlight the main pros and cons.

Reviews:
{review_text}

Summary:"""

    response = client.models.generate_content(
        model="gemini-3-flash-preview", 
        contents=prompt
    )

    summary = ReviewSummary(
        product_id=product_id,
        summary_text=response.text,
        last_updated=datetime.now(timezone.utc)
    )
    session.add(summary)
    session.commit()
    session.refresh(summary)
    return summary
