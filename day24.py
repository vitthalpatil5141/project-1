import pandas as pd
import numpy as np

df=pd.read_csv("pandas/raw_sales.csv")

df['Order_Date']=pd.to_datetime(df['Order_Date'])
df['Year']=df["Order_Date"].dt.year
df["Month"]=df['Order_Date'].dt.month
df['Month_Name']=df['Order_Date'].dt.month_name()
df["Quarter"]=df['Order_Date'].dt.quarter

print(df[['Order_Date','Year',"Month",'Month_Name','Quarter']].head())

df['Profit_Margin']=(df['Profit']/df['Sales'])*100
print(df)
df=df.columns
print(df)