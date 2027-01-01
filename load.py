import pandas as pd
import psycopg2

orders = pd.read_csv("clean_orders.csv")

# 1. Connect to the database
conn = psycopg2.connect(
    host="localhost", port=5432, dbname="shop", user="shop", password="shop"
)
cur = conn.cursor()

# 2. Create the table, only if it isn't there yet
cur.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id    INTEGER PRIMARY KEY,
        order_date  DATE NOT NULL,
        customer_id TEXT NOT NULL,
        city        TEXT,
        product     TEXT,
        quantity    INTEGER CHECK (quantity > 0),
        unit_price  INTEGER,
        status      TEXT
    )
""")

# 3. Empty the table, so running this twice doesn't load the rows twice
cur.execute("DELETE FROM orders")

# 4. Insert the clean rows one by one
for row in orders.values.tolist():
    cur.execute("INSERT INTO orders VALUES (%s, %s, %s, %s, %s, %s, %s, %s)", row)

# 5. Save the changes
conn.commit()

cur.execute("SELECT COUNT(*) FROM orders")
print("Rows in database:", cur.fetchone()[0])
conn.close()