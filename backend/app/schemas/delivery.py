from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class DeliveryResponse(BaseModel):
    id: int
    order_id: int
    partner_id: int
    assigned_at: datetime
    picked_up_at: Optional[datetime]
    delivered_at: Optional[datetime]
    estimated_delivery_time: Optional[int]

    model_config = ConfigDict(from_attributes=True)
