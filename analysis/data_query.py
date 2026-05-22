import sqlite3
import pandas as pd 

conn = sqlite3.connect('ecommerce.db')

query = """
select platform, round(avg(spend),1) as average_spend, round(avg(revenue_attributed),1) as average_revenue, round(avg(cpc),2) as average_cpc, round(avg(cpa),2) as average_cpa,
round(avg(roas),2) as average_roas
from marketing 
group by platform
order by average_roas desc
"""

df = pd.read_sql(query, conn)

df.to_csv('source/marketing_roi.csv', index=False)

print('files saved')