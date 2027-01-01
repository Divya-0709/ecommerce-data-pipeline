import pandas as pd

# Read everything as text, so pandas doesn't hide any problems
orders = pd.read_csv("orders.csv", dtype=str)

print(orders)
print("Rows:", len(orders))
print("Repeated order IDs:", orders["order_id"].duplicated().sum())
print("Missing values per column:")
print(orders.isna().sum())