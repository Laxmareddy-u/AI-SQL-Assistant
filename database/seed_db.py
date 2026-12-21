"""Fills the database with 100 customers, 50 products and 1000 orders."""
import random
import sqlite3
from datetime import date, timedelta

try:
    from database.create_db import DB_PATH, create_database
except ImportError:  # running as: python database/seed_db.py
    from create_db import DB_PATH, create_database

FIRST = ["Aarav", "Emma", "Liam", "Olivia", "Noah", "Ava", "Ethan", "Sophia", "Mason", "Isabella",
         "Lucas", "Mia", "Logan", "Amelia", "James", "Harper", "Ishaan", "Priya", "Rohan", "Ananya"]
LAST = ["Smith", "Johnson", "Brown", "Davis", "Miller", "Wilson", "Moore", "Taylor", "Anderson",
        "Thomas", "Reddy", "Sharma", "Patel", "Kumar", "Singh", "Garcia", "Martinez", "Clark"]
CITIES = ["Nashville", "Chicago", "Austin", "Seattle", "Boston", "Denver", "Miami", "Atlanta"]
CATEGORIES = {
    "Electronics": ["Headphones", "Keyboard", "Mouse", "Monitor", "Webcam", "Speaker", "Charger"],
    "Books": ["Novel", "Cookbook", "Biography", "Textbook", "Comic"],
    "Clothing": ["T-Shirt", "Jeans", "Jacket", "Sneakers", "Cap"],
    "Home": ["Lamp", "Cushion", "Mug", "Clock", "Vase"],
    "Sports": ["Football", "Yoga Mat", "Dumbbell", "Racket", "Water Bottle"],
}


def seed_database(path: str = DB_PATH) -> None:
    random.seed(42)  # same data every time
    create_database(path)
    conn = sqlite3.connect(path)
    cur = conn.cursor()

    if cur.execute("SELECT COUNT(*) FROM Customers").fetchone()[0] > 0:
        conn.close()
        return  # already seeded

    customers = []
    for i in range(1, 101):
        name = f"{random.choice(FIRST)} {random.choice(LAST)}"
        email = f"{name.lower().replace(' ', '.')}{i}@example.com"
        customers.append((name, email, random.choice(CITIES)))
    cur.executemany("INSERT INTO Customers (name, email, city) VALUES (?, ?, ?)", customers)

    products = []
    for category, items in CATEGORIES.items():
        for item in items:
            for variant in ("Basic", "Pro"):
                products.append((f"{item} {variant}", category, round(random.uniform(5, 500), 2)))
    products = products[:50]
    cur.executemany("INSERT INTO Products (name, category, price) VALUES (?, ?, ?)", products)

    start = date(2024, 1, 1)
    orders = []
    for _ in range(1000):
        d = start + timedelta(days=random.randint(0, 600))
        orders.append((random.randint(1, 100), random.randint(1, len(products)),
                       random.randint(1, 10), d.isoformat()))
    cur.executemany(
        "INSERT INTO Orders (customer_id, product_id, quantity, order_date) VALUES (?, ?, ?, ?)",
        orders,
    )
    conn.commit()
    conn.close()


if __name__ == "__main__":
    seed_database()
    print("Database seeded: 100 customers, 50 products, 1000 orders")
