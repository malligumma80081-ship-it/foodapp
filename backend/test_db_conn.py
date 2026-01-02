from app.db.database import engine, SessionLocal
from sqlalchemy import text
import sys

# Set encoding to UTF-8 just in case
if sys.stdout.encoding != 'utf-8':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def test_connection():
    try:
        # 1. Test raw connection
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1"))
            print("Successfully connected to MySQL server!")

        # 2. Check if database exists
        db_name = engine.url.database
        print(f"Checking for database: {db_name}")
            
        # 3. Try to query users table
        db = SessionLocal()
        try:
            from app.models.models import User
            count = db.query(User).count()
            print(f"Success! Found {count} users in the database.")
        except Exception as e:
            print(f"Error checking users table: {e}")
            print("The tables might not have been created yet.")
        finally:
            db.close()

    except Exception as e:
        print(f"Connection failed! Error: {e}")

if __name__ == "__main__":
    test_connection()
