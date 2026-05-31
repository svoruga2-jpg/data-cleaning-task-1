import pandas as pd

df = pd.read_csv('customer_data.csv')
df = df.drop_duplicates()
df['Age'] = df['Age'].fillna(df['Age'].median())
df['Gender'] = df['Gender'].replace({'M':'Male'})
df['Country'] = 'India'
df['JoinDate'] = pd.to_datetime(df['JoinDate'], errors='coerce')
df['Income'] = df['Income'].fillna(df['Income'].median())
df.columns = ['customer_id','name','age','gender','country','join_date','income']
df.to_csv('cleaned_customer_data.csv', index=False)
print('Data cleaning completed!')
