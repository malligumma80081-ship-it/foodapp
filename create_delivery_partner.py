
import sys
import os

# Ensure backend module is in path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models.models import User, UserRole
from app.core.security import get_password_hash

# Database connection
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:0451@localhost/foodapp"
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
db = SessionLocal()

def create_partner():
    print("Creating a new Delivery Partner...")
    
    username = input("Enter username (default: driver1): ") or "driver1"
    email = input("Enter email (default: driver1@example.com): ") or "driver1@example.com"
    password = input("Enter password (default: password123): ") or "password123"
    full_name = input("Enter full name (default: Speedy Driver): ") or "Speedy Driver"
    
    # Check if exists
    if db.query(User).filter(User.username == username).first():
        print("User with this username already exists!")
        return

    new_user = User(
        username=username,
        email=email,
        hashed_password=get_password_hash(password),
        full_name=full_name,
        role=UserRole.DELIVERY_PARTNER,
        is_active=True,
        phone="555-0199",
        address="Delivery Hub 1"
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    print(f"Successfully created Delivery Partner: {new_user.username} (ID: {new_user.id})")

if __name__ == "__main__":
    create_partner()
