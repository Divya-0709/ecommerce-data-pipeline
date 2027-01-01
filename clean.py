import pandas as pd

orders = pd.read_csv("orders.csv", dtype=str)
print("Rows before:", len(orders))

# 1. Remove repeated orders
orders = orders.drop_duplicates(subset="order_id")

# 2. Fix the city: remove spaces, capitalise
orders["city"] = orders["city"].str.strip().str.title()

# 3. Fix the status: make it all lowercase
orders["status"] = orders["status"].str.lower()

# 4. Fix the price: remove the ₹ and the comma, then turn text into numbers
orders["unit_price"] = orders["unit_price"].str.replace("₹", "").str.replace(",", "")
orders["unit_price"] = orders["unit_price"].astype(int)
orders["quantity"] = orders["quantity"].astype(int)

# 5 and 6. Separate the rows we cannot fix
is_bad = orders["customer_id"].isna() | (orders["quantity"] <= 0)
rejected = orders[is_bad]
clean = orders[~is_bad]

clean.to_csv("clean_orders.csv", index=False)
rejected.to_csv("rejected_orders.csv", index=False)

print("Clean rows:", len(clean))
print("Rejected rows:", len(rejected))
print(clean.to_string())