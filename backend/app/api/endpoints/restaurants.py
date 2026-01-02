from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.models.models import Restaurant, MenuCategory, MenuItem, User, UserRole
from app.schemas.restaurant import (
    RestaurantCreate, RestaurantUpdate, RestaurantResponse, RestaurantDetailResponse,
    MenuCategoryBase, MenuCategoryCreate, MenuCategoryResponse,
    MenuItemBase, MenuItemCreate, MenuItemUpdate, MenuItemResponse
)
from app.api.deps import get_current_active_user, RoleChecker

router = APIRouter()

# --- Restaurant Endpoints ---

@router.post("/", response_model=RestaurantResponse)
def create_restaurant(
    restaurant_in: RestaurantCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(RoleChecker([UserRole.RESTAURANT_OWNER, UserRole.ADMIN]))
):
    restaurant = Restaurant(
        **restaurant_in.model_dump(),
        owner_id=current_user.id
    )
    db.add(restaurant)
    db.commit()
    db.refresh(restaurant)
    return restaurant

@router.get("/", response_model=List[RestaurantResponse])
def list_restaurants(db: Session = Depends(get_db)):
    return db.query(Restaurant).filter(Restaurant.is_active == True).all()

@router.get("/{restaurant_id}", response_model=RestaurantDetailResponse)
def get_restaurant(restaurant_id: int, db: Session = Depends(get_db)):
    restaurant = db.query(Restaurant).filter(Restaurant.id == restaurant_id).first()
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")
    return restaurant

# --- Menu Category Endpoints ---

@router.post("/{restaurant_id}/categories", response_model=MenuCategoryResponse)
def create_category(
    restaurant_id: int,
    category_in: MenuCategoryBase, # Reusing base since ID is in path
    db: Session = Depends(get_db),
    current_user: User = Depends(RoleChecker([UserRole.RESTAURANT_OWNER, UserRole.ADMIN]))
):
    restaurant = db.query(Restaurant).filter(Restaurant.id == restaurant_id).first()
    if not restaurant:
        raise HTTPException(status_code=404, detail="Restaurant not found")
    if restaurant.owner_id != current_user.id and current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Not authorized to modify this restaurant")

    category = MenuCategory(name=category_in.name, restaurant_id=restaurant_id)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

# --- Menu Item Endpoints ---

@router.post("/categories/{category_id}/items", response_model=MenuItemResponse)
def create_menu_item(
    category_id: int,
    item_in: MenuItemBase,
    db: Session = Depends(get_db),
    current_user: User = Depends(RoleChecker([UserRole.RESTAURANT_OWNER, UserRole.ADMIN]))
):
    category = db.query(MenuCategory).filter(MenuCategory.id == category_id).first()
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    restaurant = db.query(Restaurant).filter(Restaurant.id == category.restaurant_id).first()
    if restaurant.owner_id != current_user.id and current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=403, detail="Not authorized to modify this restaurant")

    item = MenuItem(**item_in.model_dump(), category_id=category_id)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item
