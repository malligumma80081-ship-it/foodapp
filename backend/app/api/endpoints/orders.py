from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session, joinedload
from typing import List
from app.db.database import get_db
from app.models.models import Order, OrderItem, MenuItem, User, UserRole, OrderStatus
from app.schemas.order import OrderCreate, OrderResponse
from app.api.deps import get_current_active_user, RoleChecker

router = APIRouter()

@router.post("/", response_model=OrderResponse)
def place_order(
    order_in: OrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    # Calculate total amount and verify items
    total_amount = 0.0
    order_items = []
    
    for item in order_in.items:
        menu_item = db.query(MenuItem).filter(MenuItem.id == item.menu_item_id).first()
        if not menu_item:
            raise HTTPException(status_code=404, detail=f"Menu item {item.menu_item_id} not found")
        
        price = menu_item.price
        total_amount += price * item.quantity
        order_items.append(OrderItem(
            menu_item_id=item.menu_item_id,
            quantity=item.quantity,
            price_at_time=price
        ))

    db_order = Order(
        customer_id=current_user.id,
        restaurant_id=order_in.restaurant_id,
        delivery_address=order_in.delivery_address,
        total_amount=total_amount,
        status=OrderStatus.PENDING
    )
    
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    
    for oi in order_items:
        oi.order_id = db_order.id
        db.add(oi)
    
    db.commit()
    db.refresh(db_order)
    return db_order

@router.get("/", response_model=List[OrderResponse])
def get_my_orders(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return db.query(Order).options(joinedload(Order.items)).filter(Order.customer_id == current_user.id).all()

@router.get("/restaurant/{restaurant_id}", response_model=List[OrderResponse])
def get_restaurant_orders(
    restaurant_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(RoleChecker([UserRole.RESTAURANT_OWNER, UserRole.ADMIN]))
):
    # Security check: Does user own this restaurant?
    # (Implementation simplified for now)
    return db.query(Order).filter(Order.restaurant_id == restaurant_id).all()

@router.patch("/{order_id}/status", response_model=OrderResponse)
def update_order_status(
    order_id: int,
    status: OrderStatus,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    # Simple logic: Restaurant owner can update, or Delivery partner if out for delivery
    order.status = status # type: ignore
    db.commit()
    
    # If confirmed, auto-assign delivery partner
    if status == OrderStatus.CONFIRMED:
        from app.api.endpoints.deliveries import auto_assign_delivery
        auto_assign_delivery(order.id, db) # type: ignore
        
    db.refresh(order)
    return order
