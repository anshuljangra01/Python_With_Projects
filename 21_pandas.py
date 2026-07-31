# Pandas Library
import streamlit as st
# pd.series
import pandas as pd
data =pd.Series([10,20,30,40])
print(data)

# 2d array with data frame 
student = {
    "name": ["jai","Ansh","charli"],
    "age":[20,21,23],
    "marks": [89,78,86]
}

df = pd.DataFrame(student)
print(df)

#pd.read_csv()
# df =pd.read_csv("Diwali Sales Data.csv",encoding="unicode_escape")
# print(df.head())
# print(df.tail())

# print(df.info())
# print(df.describe())

# print(df.shape)

# print(df.columns)

# print(df.loc[0])

# print(df.iloc[2])
# print(df.iloc[[0, 2], [1, 3]])

df =pd.read_csv("pizza_types.csv",encoding="unicode_escape")
print(df.head())

print(df.sort_values(by="pizza_type_id"))
# ingredients

df.drop("ingredients",axis=1, inplace=True)
print(df.head())

df_clean =df.fillna(0)
print(df_clean)

df_clean = df.dropna()
print(df_clean)


# merged 

df_employees = pd.DataFrame({
    'ID':[1,2,3],
    'Name': ['Charlie', 'Delta', 'Echo']
})

df_roles = pd.DataFrame({
    'ID':[1,2,3],
    'Role': ['Manager', 'Developer', 'Designer']
})

df_merged = pd.merge(df_employees, df_roles, on='ID')

print("--- Merged Employee Profiles ---")
print(df_merged)








# concat


