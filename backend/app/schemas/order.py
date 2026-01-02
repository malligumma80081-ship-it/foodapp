from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from datetime import datetime
from app.models.models import OrderStatus

class OrderItemBase(BaseModel):
    menu_item_id: int
    quantity: int

class OrderItemResponse(OrderItemBase):
    id: int
    price_at_time: float
    model_config = ConfigDict(from_attributes=True)

class OrderCreate(BaseModel):
    restaurant_id: int
    delivery_address: str
    items: List[OrderItemBase]

class OrderResponse(BaseModel):
    id: int
    customer_id: int
    restaurant_id: int
    status: OrderStatus
    total_amount: float
    delivery_address: str
    created_at: datetime
    updated_at: Optional[datetime]
    items: List[OrderItemResponse]
    
    model_config = ConfigDict(from_attributes=True)
