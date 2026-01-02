
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.models import Order, OrderItem, User
from app.schemas.order import OrderResponse
from typing import List
from pydantic import TypeAdapter

# Database connection
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:0451@localhost/foodapp"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
session = SessionLocal()

def debug_orders():
    print("Fetching all orders from DB...")
    orders = session.query(Order).all()
    print(f"Found {len(orders)} orders.")

    for order in orders:
        print(f"Checking Order ID: {order.id}, Status: {order.status}")
        try:
            # Validate against Pydantic model
            OrderResponse.model_validate(order)
            print("  - Pydantic Validation: OK")
        except Exception as e:
            print(f"  - Pydantic Validation: FAILED")
            print(e)
            
        # Check items specifically
        print(f"  - Items count: {len(order.items)}")
        for item in order.items:
            print(f"    - Item ID: {item.id}, Menu ID: {item.menu_item_id}, Qty: {item.quantity}, Price: {item.price_at_time}")

if __name__ == "__main__":
    debug_orders()
