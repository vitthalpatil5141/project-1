import pandas as pd

df=pd.read_csv("pandas/Retail_Sales.csv")
print(df)

print(df.head(10))
print(df.tail())
print(df.shape)
print(df.columns)
print(df.describe())
print(df.info())
print(df.dtypes)
profile=pd.dataFrame({
    'column name':df.columns,
    "unique values":df.nunique().values,
    'data type':df.dtypes.astype(str).values,
    "missing values":df.isnull().sum().values,
    "examole values":[df[c].dropna().unique()[:3].tolist() for c in df.columns]

})
print(profile)
print(df["Category"].unique())
print(df["Region"].unique())
print(df["Category"].value_counts())
print(df["Region"].value_counts())
print(df["Category"].value_counts())

print(len(df))
print(df.isnull().sum())