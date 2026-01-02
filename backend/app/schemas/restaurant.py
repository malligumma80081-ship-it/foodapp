from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from datetime import datetime

class MenuItemBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    image_url: Optional[str] = None
    is_available: bool = True

class MenuItemCreate(MenuItemBase):
    category_id: int

class MenuItemUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    image_url: Optional[str] = None
    is_available: Optional[bool] = None

class MenuItemResponse(MenuItemBase):
    id: int
    category_id: int
    model_config = ConfigDict(from_attributes=True)

class MenuCategoryBase(BaseModel):
    name: str

class MenuCategoryCreate(MenuCategoryBase):
    restaurant_id: int

class MenuCategoryResponse(MenuCategoryBase):
    id: int
    restaurant_id: int
    items: List[MenuItemResponse] = []
    model_config = ConfigDict(from_attributes=True)

class RestaurantBase(BaseModel):
    name: str
    address: str
    cuisine_type: Optional[str] = None

class RestaurantCreate(RestaurantBase):
    pass

class RestaurantUpdate(BaseModel):
    name: Optional[str] = None
    address: Optional[str] = None
    cuisine_type: Optional[str] = None
    is_active: Optional[bool] = None

class RestaurantResponse(RestaurantBase):
    id: int
    owner_id: int
    rating: float
    is_active: bool
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class RestaurantDetailResponse(RestaurantResponse):
    categories: List[MenuCategoryResponse] = []
