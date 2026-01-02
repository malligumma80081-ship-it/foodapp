USE foodapp;

-- Use owner1 (id 2) for all new restaurants for simplicity in this demo
-- Adding 20 Restaurants
INSERT INTO restaurants (owner_id, name, address, cuisine_type, rating) VALUES 
(2, 'Tandoori Nights', '789 Curry Lane, Mumbai', 'Indian', 4.8),
(2, 'Sushi Zen', '101 Tokyo Way, Downtown', 'Japanese', 4.9),
(2, 'Taco Loco', '55 Mexico Drive, Market St', 'Mexican', 4.5),
(2, 'Wok Express', '22 Beijing Path, Uptown', 'Chinese', 4.3),
(2, 'Pasta Bella', '88 Venice Boulevard', 'Italian', 4.7),
(2, 'Grill Master', '15 Texas Avenue', 'American', 4.6),
(2, 'Pho Ever', '44 Hanoi Road', 'Vietnamese', 4.4),
(2, 'Seoul Kitchen', '33 Seoul Square', 'Korean', 4.7),
(2, 'Greek Delight', '66 Athens Street', 'Greek', 4.2),
(2, 'Mediterranean Oasis', '12 Nile View', 'Mediterranean', 4.5),
(2, 'Sweet Treats', '99 Candy Cane Lane', 'Desserts', 4.9),
(2, 'Green Garden', '77 Spinach Row', 'Healthy', 4.4),
(2, 'Burger Blast', '11 Patty Place', 'Fast Food', 4.1),
(2, 'Ocean Catch', '25 Harbor Pier', 'Seafood', 4.6),
(2, 'Smoky BBQ', '60 Hickory Lane', 'American', 4.7),
(2, 'The French Bistro', '50 Paris Plaza', 'French', 4.8),
(2, 'Bangkok Spice', '90 Thai Terrace', 'Thai', 4.5),
(2, 'Golden Bakery', '10 Wheat Fields', 'Bakery', 4.9),
(2, 'Prime Steaks', '80 Butcher Street', 'Steakhouse', 4.8),
(2, 'Mezze Magic', '35 Lebanon Lane', 'Middle Eastern', 4.6);

-- Get IDs of newly added restaurants (starts from 3 to 22)
-- Adding Menu Categories for each
INSERT INTO menu_categories (restaurant_id, name) VALUES 
(3, 'Main Course'), (3, 'Starters'),
(4, 'Sushi Rolls'), (4, 'Ramen'),
(5, 'Tacos'), (5, 'Burritos'),
(6, 'Noodles'), (6, 'Dim Sum'),
(7, 'Pasta'), (7, 'Desserts'),
(8, 'Steaks'), (8, 'Sides'),
(9, 'Soups'), (9, 'Appetizers'),
(10, 'Rice Bowls'), (10, 'Sides'),
(11, 'Gyros'), (11, 'Salads'),
(12, 'Hummus'), (12, 'Main Dish'),
(13, 'Cakes'), (13, 'Ice Cream'),
(14, 'Salads'), (14, 'Smoothies'),
(15, 'Burgers'), (15, 'Drinks'),
(16, 'Fish Dishes'), (16, 'Starters'),
(17, 'Ribs'), (17, 'Sides'),
(18, 'Main Course'), (18, 'Wine'),
(19, 'Curries'), (19, 'Starters'),
(20, 'Pastries'), (20, 'Coffee'),
(21, 'Beef Steaks'), (21, 'Sides'),
(22, 'Kebabs'), (22, 'Mezze');

-- Adding Menu Items (A few for each category)
INSERT INTO menu_items (category_id, name, description, price, image_url) VALUES 
(4, 'Butter Chicken', 'Rich tomato and cream based chicken curry', 350.00, '🍛'),
(4, 'Paneer Tikka', 'Smoked cottage cheese cubes with spices', 250.00, '🧀'),
(6, 'Dragon Roll', 'Eel, crab and avocado roll', 550.00, '🍣'),
(7, 'Spicy Shoyu Ramen', 'Wheat noodles in spicy soy broth', 480.00, '🍜'),
(8, 'Beef Tacos', 'Three soft shell tacos with ground beef', 280.00, '🌮'),
(9, 'Chicken Burrito', 'Large tortilla wrapped with rice and chicken', 320.00, '🌯'),
(10, 'Schezwan Noodles', 'Spicy stir-fried vegetable noodles', 180.00, '🍝'),
(11, 'Chicken Momos', 'Steamed dumplings with chicken filling', 150.00, '🥟'),
(12, 'Lasagna', 'Layered pasta with meat sauce and cheese', 450.00, '🍝'),
(14, 'Ribeye Steak', 'Premium grilled ribeye with herbs', 950.00, '🥩'),
(16, 'Beef Pho', 'Traditional Vietnamese noodle soup with beef', 380.00, '🍲'),
(18, 'Bibimbap', 'Mixed rice with vegetables and egg', 420.00, '🥘'),
(20, 'Chicken Gyro', 'Pita bread stuffed with chicken and tzatziki', 260.00, '🥙'),
(22, 'Classic Hummus', 'Creamy chickpea dip with olive oil', 180.00, '🥣'),
(24, 'Chocolate Lava Cake', 'Warm cake with melting core', 220.00, '🍰'),
(26, 'Quinoa Salad', 'Fresh quinoa with lemon and mint', 240.00, '🥗'),
(28, 'Monster Burger', 'Double patty with triple cheese', 350.00, '🍔'),
(30, 'Grilled Salmon', 'Wild salmon with asparagus', 750.00, '🐟'),
(32, 'BBQ Ribs', 'Slow cooked pork ribs with smoky sauce', 850.00, '🍖'),
(40, 'Filet Mignon', 'Tenderest cut of beef, grilled to perfection', 1200.00, '🥩'),
(42, 'Assorted Mezze', 'Platter of various small dishes', 650.00, '🥘');
