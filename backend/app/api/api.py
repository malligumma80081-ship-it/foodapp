from fastapi import APIRouter
from app.api.endpoints import auth, restaurants, orders, deliveries, reviews, analytics

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(restaurants.router, prefix="/restaurants", tags=["restaurants"])
api_router.include_router(orders.router, prefix="/orders", tags=["orders"])
api_router.include_router(deliveries.router, prefix="/deliveries", tags=["deliveries"])
api_router.include_router(reviews.router, prefix="/reviews", tags=["reviews"])
api_router.include_router(analytics.router, prefix="/analytics", tags=["analytics"])
