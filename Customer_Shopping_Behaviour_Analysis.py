#!/usr/bin/env python
# coding: utf-8

# In[1]:


# Loading the dataset using pandas

import pandas as pd
df = pd.read_csv('customer_shopping_behavior.csv')


# In[2]:


df.head()


# In[3]:


# Summary statistics using .describe()

df.describe(include = 'all')


# In[4]:


# Checking if missing data or null values are present in the dataset

df.isnull().sum()


# In[5]:


# Imputing missing values in Review Rating column with the median rating of the product category

df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))


# In[6]:


df.isnull().sum()


# In[7]:


# Renaming columns according to snake casing for better readability and documentation

df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ','_')
df = df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})


# In[8]:


df.columns


# In[9]:


# create a new column age_group
labels = ['Young Adult', 'Adult', 'Middle-aged', 'Senior']
df['age_group'] = pd.qcut(df['age'], q=4, labels=labels)


# In[10]:


df[['age','age_group']].head(10) #checking 10 columns


# In[11]:


# create new column purchase_frequency_days

frequency_mapping = {
    'Fortnightly': 14,
    'Weekly': 7,
    'Monthly': 30,
    'Quarterly': 90,
    'Bi-Weekly': 14,
    'Annually': 365,
    'Every 3 Months': 90
}

df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)


# In[12]:


df[['purchase_frequency_days','frequency_of_purchases']].head(10)


# In[13]:


df[['discount_applied','promo_code_used']].head(10)


# In[14]:


(df['discount_applied'] == df['promo_code_used']).all()


# In[15]:


# Dropping promo code used column

df = df.drop('promo_code_used', axis=1)


# In[16]:


df.columns


# CODE FOR MYSQL

# In[19]:


get_ipython().system('pip install pymysql sqlalchemy')


# In[20]:


from sqlalchemy import create_engine

# MySQL connection
username = "root"
password = "Poorva123!"
host = "127.0.0.1"
port = "3306"
database = "Customer_Trend_Data_Analysis"

engine = create_engine(f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}")

# Write DataFrame to MySQL
table_name = "customer"   # choose any table name
df.to_sql(table_name, engine, if_exists="replace", index=False)

# Read back sample
pd.read_sql("SELECT * FROM customer LIMIT 5;", engine)

