import sqlite3
import pandas as pd 

conn = sqlite3.connect('ecommerce.db')

query = """
select channel, round(avg(gross_revenue),1) as average_order_value, round(avg(profit),1) as average_profit, round((sum(if(returned = 'Yes',1.0)) / count(*)) * 100, 1) as return_rate
from orders 
group by channel
order by average_profit desc
"""

df = pd.read_sql(query, conn)

df.to_csv('source/channel_analysis_summary.csv', index=False)
df.to_sql('channel_analysis_summary.csv',conn, if_exists='replace', index=False)

print('saved')