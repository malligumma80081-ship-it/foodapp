from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from app.db.database import get_db
from app.models.models import Order, Delivery, Restaurant, Review, User, OrderStatus
from app.api.deps import RoleChecker, UserRole

router = APIRouter()

@router.get("/delivery-performance")
def get_delivery_performance(
    db: Session = Depends(get_db),
    current_user: User = Depends(RoleChecker([UserRole.ADMIN]))
):
    # Avg delivery time comparison
    # delivery_time = delivered_at - assigned_at
    results = db.query(
        User.username,
        func.avg(
            func.julianday(Delivery.delivered_at) - func.julianday(Delivery.assigned_at)
        ).label('avg_time_days')
    ).join(User, Delivery.partner_id == User.id).filter(Delivery.delivered_at.isnot(None)).group_by(User.id).all()
    
    # Convert days to minutes (SQLAlchemy/SQLite specific helper)
    return [{"partner": r.username, "avg_time_minutes": int(r.avg_time_days * 1440) if r.avg_time_days else 0} for r in results]

@router.get("/peak-hours")
def get_peak_hours(
    db: Session = Depends(get_db),
    current_user: User = Depends(RoleChecker([UserRole.ADMIN]))
):
    # Extract hour from created_at
    results = db.query(
        func.strftime('%H', Order.created_at).label('hour'),
        func.count(Order.id).label('order_count')
    ).group_by('hour').order_by('hour').all()
    
    return [{"hour": r.hour, "count": r.order_count} for r in results]

@router.get("/restaurant-rankings")
def get_restaurant_rankings(
    db: Session = Depends(get_db),
    current_user: User = Depends(RoleChecker([UserRole.ADMIN]))
):
    results = db.query(
        Restaurant.name,
        Restaurant.rating,
        func.count(Order.id).label('total_orders')
    ).join(Order, Restaurant.id == Order.restaurant_id).group_by(Restaurant.id).order_by(desc('total_orders'), desc(Restaurant.rating)).all()
    
    return [{"name": r.name, "rating": r.rating, "orders": r.total_orders} for r in results]
