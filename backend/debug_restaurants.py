
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.models import Restaurant
from app.schemas.restaurant import RestaurantResponse
from typing import List

# Database connection
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:0451@localhost/foodapp"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
session = SessionLocal()

def debug_restaurants():
    print("Fetching all restaurants from DB...")
    restaurants = session.query(Restaurant).all()
    print(f"Found {len(restaurants)} restaurants.")

    for r in restaurants:
        print(f"Checking Restaurant ID: {r.id}, Name: {r.name}, Active: {r.is_active}")
        try:
            # Validate against Pydantic model
            # Note: The endpoint returns a List[RestaurantResponse], so each item is serialized.
            # We simulate what Pydantic does.
            data = RestaurantResponse.model_validate(r)
            print("  - Pydantic Validation: OK")
            print(data.model_dump())
        except Exception as e:
            print(f"  - Pydantic Validation: FAILED")
            print(e)
            
if __name__ == "__main__":
    debug_restaurants()
