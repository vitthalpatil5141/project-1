import pandas as pd
df=pd.read_csv('pandas/raw_sales.csv')
print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print(df.isnull().sum())
print(df.duplicated().sum())
print(df.drop_duplicates())
print(df.shape)
print(df.duplicated().sum())
df=df.drop_duplicates()
print(df.shape)
print(df.dtypes)
df['City']=df["City"].str.title()
df['Product']=df["Product"].str.title()
df['Sales_Channel']=df['Sales_Channel'].str.title()
df['Payment_Method']=df["Payment_Method"].str.title()
df['Order_Status']=df['Order_Status'].str.title()

df['Order_Date']=pd.to_datetime(
    df['Order_Date'],
    format='mixed',
    dayfirst=True,
    errors='coerce')

numeric_column=[
    'Quantity','Unit_Price',
    'Discount',
    'Sales_Amount'
    
]
for col in numeric_column:
    df[col]=pd.to_numeric(df[col],errors='coerce')