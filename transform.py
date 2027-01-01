import psycopg2

conn = psycopg2.connect(
    host="localhost", port=5432, dbname="shop", user="shop", password="shop"
)
cur = conn.cursor()

# Read the SQL file and run it
with open("transform.sql") as file:
    cur.execute(file.read())

conn.commit()
conn.close()
print("Reports created")