import sqlite3

conn = sqlite3.connect('database.db')

cursor = conn.cursor()

# USERS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    email TEXT,
    password TEXT
)
""")

# PRODUCTS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS products(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    price INTEGER,
    image TEXT
)
""")

# CART TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS cart(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT,
    price INTEGER
)
""")

# CHECK PRODUCTS EXIST
cursor.execute("SELECT * FROM products")

data = cursor.fetchall()

if len(data) == 0:

    cursor.execute("""
    INSERT INTO products(name,price,image)
    VALUES
    ('iPhone 15',80000,'phone.jpg'),
    ('HP Laptop',55000,'laptop.jpg'),
    ('Smart Watch',5000,'watch.jpg'),
    ('Headphones',3000,'headphone.jpg')
    """)

conn.commit()

print("Database Created Successfully")

conn.close()