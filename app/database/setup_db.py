from sqlalchemy import text
from app.database.db import engine


def setup_database():
    with engine.begin() as connection:

        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT,
                city TEXT
            )
        """))

        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                category TEXT,
                price REAL
            )
        """))

        connection.execute(text("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY,
                customer_id INTEGER,
                product_id INTEGER,
                quantity INTEGER,
                order_date TEXT,
                FOREIGN KEY (customer_id) REFERENCES customers(id),
                FOREIGN KEY (product_id) REFERENCES products(id)
            )
        """))

        connection.execute(text("""
            INSERT INTO customers (id, name, email, city) VALUES
            (1, 'Rahul Sharma', 'rahul@example.com', 'Mumbai'),
            (2, 'Priya Patel', 'priya@example.com', 'Delhi'),
            (3, 'Amit Kumar', 'amit@example.com', 'Pune'),
            (4, 'Neha Singh', 'neha@example.com', 'Mumbai')
        """))

        connection.execute(text("""
            INSERT INTO products (id, name, category, price) VALUES
            (1, 'Laptop', 'Electronics', 75000),
            (2, 'Mouse', 'Electronics', 1200),
            (3, 'Keyboard', 'Electronics', 2500),
            (4, 'Monitor', 'Electronics', 18000)
        """))

        connection.execute(text("""
            INSERT INTO orders
            (id, customer_id, product_id, quantity, order_date) VALUES
            (1, 1, 1, 1, '2026-08-01'),
            (2, 1, 2, 2, '2026-08-02'),
            (3, 2, 3, 1, '2026-08-03'),
            (4, 3, 4, 2, '2026-08-04'),
            (5, 4, 2, 3, '2026-08-05')
        """))


if __name__ == "__main__":
    setup_database()
    print("Database setup complete.")