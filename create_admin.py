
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

def create_admin():
    print("Creating a new Admin User...")
    
    username = "admin"
    email = "admin@foodapp.com"
    password = "adminpassword"
    full_name = "System Admin"
    
    # Check if exists
    existing_user = db.query(User).filter(User.username == username).first()
    if existing_user:
        print(f"User {username} already exists (ID: {existing_user.id}). Updating role to Admin.")
        existing_user.role = UserRole.ADMIN
        db.commit()
        return

    new_user = User(
        username=username,
        email=email,
        hashed_password=get_password_hash(password),
        full_name=full_name,
        role=UserRole.ADMIN,
        is_active=True,
        phone="123-456-7890",
        address="Headquarters"
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    print(f"Successfully created Admin: {new_user.username} (ID: {new_user.id})")

if __name__ == "__main__":
    create_admin()
