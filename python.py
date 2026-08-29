
import pandas as pd
df = pd.read_csv("customer_shopping_behavior.csv")
#print(df.head())
#print(df.info())
#print(df.describe(include='all'))
#print(df.isnull().sum())
#df['Review Rating']=df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))
#print(df.isnull().sum())
#df.columns = df.columns.str.lower()
#df.columns = df.columns.str.replace(' ','_')
#df = df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})
#print(df.columns)
#Create a column age_group
labels = ['Young Adult','Adult','Middle-aged','Senior']
df['age_group']= pd.qcut(df['age'],q=4,labels = labels)
print(df[['age','age_group']].head(10))

