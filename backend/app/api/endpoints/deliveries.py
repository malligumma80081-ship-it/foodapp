from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.models.models import Order, Delivery, User, UserRole, OrderStatus
from app.schemas.delivery import DeliveryResponse
from app.api.deps import get_current_active_user, RoleChecker
from datetime import datetime

router = APIRouter()

def auto_assign_delivery(order_id: int, db: Session):
    # Simple auto-assignment: Find first available delivery partner
    # In a real app, this would use location/proximity
    partner = db.query(User).filter(User.role == UserRole.DELIVERY_PARTNER, User.is_active == True).first()
    
    if partner:
        delivery = Delivery(
            order_id=order_id,
            partner_id=partner.id,
            estimated_delivery_time=30 # hardcoded 30 mins
        )
        db.add(delivery)
        db.commit()
        return delivery
    return None

@router.post("/assign/{order_id}", response_model=DeliveryResponse)
def manual_assign(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(RoleChecker([UserRole.ADMIN]))
):
    delivery = auto_assign_delivery(order_id, db)
    if not delivery:
        raise HTTPException(status_code=404, detail="No delivery partners available")
    return delivery

@router.get("/my-deliveries", response_model=List[DeliveryResponse])
def get_my_deliveries(
    db: Session = Depends(get_db),
    current_user: User = Depends(RoleChecker([UserRole.DELIVERY_PARTNER]))
):
    return db.query(Delivery).filter(Delivery.partner_id == current_user.id).all()

@router.patch("/{delivery_id}/pickup", response_model=DeliveryResponse)
def pickup_order(
    delivery_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(RoleChecker([UserRole.DELIVERY_PARTNER]))
):
    delivery = db.query(Delivery).filter(Delivery.id == delivery_id).first()
    if not delivery or delivery.partner_id != current_user.id: # type: ignore
        raise HTTPException(status_code=404, detail="Delivery assignment not found")
    
    delivery.picked_up_at = datetime.utcnow() # type: ignore
    # Update order status too
    order = db.query(Order).filter(Order.id == delivery.order_id).first()
    if order:
        order.status = OrderStatus.OUT_FOR_DELIVERY # type: ignore
    
    db.commit()
    db.refresh(delivery)
    return delivery

@router.patch("/{delivery_id}/delivered", response_model=DeliveryResponse)
def deliver_order(
    delivery_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(RoleChecker([UserRole.DELIVERY_PARTNER]))
):
    delivery = db.query(Delivery).filter(Delivery.id == delivery_id).first()
    if not delivery or delivery.partner_id != current_user.id: # type: ignore
        raise HTTPException(status_code=404, detail="Delivery assignment not found")
    
    delivery.delivered_at = datetime.utcnow() # type: ignore
    # Update order status too
    order = db.query(Order).filter(Order.id == delivery.order_id).first()
    if order:
        order.status = OrderStatus.DELIVERED # type: ignore
    
    db.commit()
    db.refresh(delivery)
    return delivery
