from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.db.database import get_db
from app.models.models import Order, Review, Restaurant, User, OrderStatus
from app.schemas.review import ReviewCreate, ReviewResponse
from app.api.deps import get_current_active_user

router = APIRouter()

@router.post("/", response_model=ReviewResponse)
def create_review(
    review_in: ReviewCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    # Verify order exists and is delivered
    order = db.query(Order).filter(Order.id == review_in.order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if order.status != OrderStatus.DELIVERED:
        raise HTTPException(status_code=400, detail="Can only review delivered orders")
    if order.customer_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to review this order")
    
    # Check if review already exists
    existing_review = db.query(Review).filter(Review.order_id == review_in.order_id).first()
    if existing_review:
        raise HTTPException(status_code=400, detail="Order already reviewed")

    review = Review(
        **review_in.model_dump(),
        customer_id=current_user.id
    )
    db.add(review)
    db.commit()
    db.refresh(review)
    
    # Update Restaurant Rating
    restaurant = db.query(Restaurant).filter(Restaurant.id == order.restaurant_id).first()
    if restaurant:
        avg_rating = db.query(func.avg(Review.rating)).join(Order).filter(Order.restaurant_id == restaurant.id).scalar()
        restaurant.rating = float(avg_rating) if avg_rating else 0.0
        db.commit()

    return review
