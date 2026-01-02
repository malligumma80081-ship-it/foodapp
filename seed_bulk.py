import pymysql
import os
import random
from dotenv import load_dotenv

load_dotenv()

# Extract connection details from DATABASE_URL
db_url = os.getenv("DATABASE_URL", "mysql+pymysql://root:0451@localhost/foodapp")
try:
    parts = db_url.split("://")[1]
    user_pass, host_db = parts.split("@")
    user, password = user_pass.split(":")
    host, db_name = host_db.split("/")
except Exception:
    user, password, host, db_name = "root", "0451", "localhost", "foodapp"

def seed_bulk():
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
            restaurants = [
                ("Royal Biryani", "Hyderabad", "Indian"),
                ("Dhaba Express", "Delhi", "Indian"),
                ("South Spice", "Chennai", "Indian"),
                ("Punjab Grill", "Chandigarh", "Indian"),
                ("Goan Shores", "Goa", "Indian"),
                ("Kolkata Kitchen", "Kolkata", "Indian"),
                ("Mughal Darbar", "Lucknow", "Indian"),
                ("Rajasthani Thali", "Jaipur", "Indian"),
                ("Mumbai Street Food", "Mumbai", "Indian"),
                ("Kerala Cafe", "Kochi", "Indian"),
                ("The Curry House", "Pune", "Indian"),
                ("Spicy Affair", "Bangalore", "Indian"),
                ("Namaste India", "Bhopal", "Indian"),
                ("Taste of Punjab", "Amritsar", "Indian"),
                ("Indigo Deli", "Mumbai", "American"),
                ("Brooklyn Burgers", "Delhi", "American"),
                ("Pizza Italia", "Pune", "Italian"),
                ("Wok on Fire", "Bangalore", "Chinese"),
                ("The Dragon's Den", "Hyderabad", "Chinese"),
                ("Cafe Coffee Day", "National", "Cafe")
            ]

            indian_dishes = [
                "Paneer Tikka", "Butter Chicken", "Dal Makhani", "Chicken Biryani", "Veg Pulao",
                "Aloo Gobi", "Chana Masala", "Gulab Jamun", "Garlic Naan", "Palak Paneer",
                "Tandoori Roti", "Chicken Kebabs", "Mutton Rogan Josh", "Fish Curry", "Masala Dosa",
                "Idli Sambar", "Vada Pav", "Pav Bhaji", "Malai Kofta", "Rasmalai"
            ]

            american_dishes = ["Classic Burger", "Cheese Pizza", "Coke", "French Fries", "Chicken Wings", "Hot Dog", "Onion Rings", "Steak", "Mac & Cheese", "Apple Pie"]
            chinese_dishes = ["Manchurian", "Fried Rice", "Noodles", "Spring Rolls", "Dim Sums", "Kung Pao Chicken", "Szechuan Paneer", "Soup", "Chili Chicken", "Bao"]

            for res_name, res_addr, res_cuisine in restaurants:
                # Insert Restaurant
                cursor.execute(
                    "INSERT INTO restaurants (owner_id, name, address, cuisine_type, rating) VALUES (%s, %s, %s, %s, %s)",
                    (2, res_name, res_addr, res_cuisine, round(random.uniform(3.8, 4.9), 1))
                )
                restaurant_id = cursor.lastrowid

                # Insert Category
                cursor.execute("INSERT INTO menu_categories (restaurant_id, name) VALUES (%s, %s)", (restaurant_id, "Specialties"))
                category_id = cursor.lastrowid

                # Select menu items based on cuisine
                if res_cuisine == "Indian":
                    items = random.sample(indian_dishes, 10)
                elif res_cuisine == "American":
                    items = random.sample(american_dishes, 10)
                elif res_cuisine == "Chinese":
                    items = random.sample(chinese_dishes, 10)
                else:
                    items = indian_dishes[:10]

                # Insert 10 Menu Items with price between 150 and 250
                for item_name in items:
                    price = random.randint(150, 250)
                    cursor.execute(
                        "INSERT INTO menu_items (category_id, name, description, price, image_url) VALUES (%s, %s, %s, %s, %s)",
                        (category_id, item_name, f"Authentic {item_name} made with fresh ingredients.", price, "item")
                    )

            connection.commit()
            print("Successfully added 20 restaurants with 10 menu items each (Prices: 150 - 250)!")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'connection' in locals():
            connection.close() # type: ignore

if __name__ == "__main__":
    seed_bulk()
