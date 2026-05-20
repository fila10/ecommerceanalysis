import pandas as pd
import sqlite3

conn = sqlite3.connect('ecommerce.db')

# load csv
orders = pd.read_csv("source/orders.csv")
products = pd.read_csv("source/products.csv")
marketing = pd.read_csv("source/marketing_spend.csv")

# push into sqlite tables
orders.to_sql('orders', conn, if_exists='replace', index=False)
products.to_sql('products', conn, if_exists='replace', index=False)
marketing.to_sql('marketing', conn, if_exists='replace', index=False)

print("database created")