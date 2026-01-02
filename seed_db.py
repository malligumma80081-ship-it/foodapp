import pymysql
import os
from dotenv import load_dotenv

load_dotenv()

# Extract connection details from DATABASE_URL
# Format: mysql+pymysql://root:0451@localhost/foodapp
db_url = os.getenv("DATABASE_URL", "")
try:
    # Basic parsing for the expected format
    parts = db_url.split("://")[1]
    user_pass, host_db = parts.split("@")
    user, password = user_pass.split(":")
    host, db_name = host_db.split("/")
except Exception:
    user, password, host, db_name = "root", "0451", "localhost", "foodapp"

def seed():
    try:
        connection = pymysql.connect(
            host=host,
            user=user,
            password=password,
            database=db_name,
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor
        )
        with connection.cursor() as cursor:
            # Read the SQL file
            with open('more_restaurants.sql', 'r', encoding='utf-8') as f:
                sql_content = f.read()
            
            # Split by semicolon (basic split)
            statements = sql_content.split(';')
            for statement in statements:
                if statement.strip():
                    cursor.execute(statement)
            
            connection.commit()
            print("Successfully added 20 restaurants and menu items!")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'connection' in locals():
            connection.close() # type: ignore

if __name__ == "__main__":
    seed()
