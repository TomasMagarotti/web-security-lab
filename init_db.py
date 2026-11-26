import sqlite3

DB_NAME = "products.db"

products = [
    (1, "Dog leash", "Pets", 12.99, 1),
    (2, "Cat bed", "Pets", 24.50, 1),
    (3, "T-shirt", "Clothing", 19.99, 1),
    (4, "Sneakers", "Clothing", 59.99, 1),
    (5, "Coffee beans", "Food & Drink", 8.50, 1),
    (6, "Unreleased pet accessory", "Pets", 99.00, 0),
]

with sqlite3.connect(DB_NAME) as connection:
    connection.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL,
            released INTEGER NOT NULL DEFAULT 1
        )
    """)

    connection.executemany("""
        INSERT OR IGNORE INTO products
            (id, name, category, price, released)
        VALUES (?, ?, ?, ?, ?)
    """, products)

print("Database initialized successfully.")
