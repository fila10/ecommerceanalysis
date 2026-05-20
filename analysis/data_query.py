import sqlite3
import pandas as pd 

conn = sqlite3.connect('ecommerce.db')

query = """
select primary_category as product, round(sum(gross_revenue),1) as total_revenue , round(sum(total_costs),1) as total_cost, round(sum(profit),1) as total_profit, round(((sum(profit)/ sum(gross_revenue)) * 100),1) as profit_margin
from orders 
group by primary_category
order by profit_margin desc
"""

df = pd.read_sql(query, conn)
df.to_sql("category_profit_summary", conn, if_exists="replace", index=False)
df.to_csv("source/category_profit_summary.csv", index=False)

print("Saved to SQLite + CSV successfully!")