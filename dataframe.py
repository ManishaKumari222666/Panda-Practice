import pandas as pd

data = {
    "Name": ["Manisha", "Ravi", "Priya", "Varsha", "Nikku"],
    "Age": [25, 28, 24, 28, 30],
    "City": ["Kolkata", "Delhi", "Mumbai", "Kolkata", "Pune"]
}

df = pd.DataFrame(data)
print("table: \n", df)

print("No of Rows and Column: \n ", df.shape)

print("2 rows: \n ", df.head(2))

print("2 row from bottom:\n", df.tail(2))

print("rows between index 2 and 5:\n ", df[2:5])

print("number of columns:",df.columns)

print("Only Name column:\n", df.Name)

print("Only Name column:\n",df['Name'])

print("Name, Age column:\n",df[['Name', 'Age']])

print("Max Age:\n",df['Age'].max())

print("All values:\n",df.describe())

print("Max Age:\n",df['Age'].max())

result = df[['Age','City']][df.Age==df['Age'].max()]
print(result)

df.set_index('City', inplace=True)  # City as Index

print(df)

print(df.loc['Kolkata'])    # Find Index with Kolkata rows

df.reset_index(inplace=True)    #Reset DataFrame

print(df)