import os
from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

load_dotenv()

def ensure_database_exists(url):
    # Split the URL to get the connection string without the database name
    if "mysql" in url:
        base_url, db_name = url.rsplit('/', 1)
        # Connect to MySQL server without specifying a database
        engine = create_engine(base_url)
        with engine.connect() as conn:
            conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {db_name}"))
            conn.commit()
        engine.dispose()

SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "mysql+pymysql://root:0451@localhost/foodapp")

# Create the database if it doesn't exist
try:
    ensure_database_exists(SQLALCHEMY_DATABASE_URL)
except Exception as e:
    print(f"Warning: Could not ensure database existence: {e}")

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    pool_recycle=3600,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
