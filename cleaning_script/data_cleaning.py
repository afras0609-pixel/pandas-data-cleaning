import pandas as pd
df = pd.read_csv('data_set/orders_messy.csv',index_col ='order_id')

df['status'] = df['status'].str.strip().str.title()
df['category'] = df['category'].str.strip().str.title()
df = df.drop_duplicates()


df['order_date'] = pd.to_datetime(df['order_date'],format='mixed')



df['quantity'] = df['quantity'].abs() 
df['total'] = df['total'].str.replace('$','')


df = df.fillna({"payment_method":"Card"})
df = df.fillna({"discount_pct":0})
df = df.sort_index()
print(df.to_string())


df.to_csv('data_set/orders_data_clean.csv')



