import pandas as pd

data = {
    "Name": ["Manisha", "Ravi", "Priya", "Varsha", "Nikku"],
    "Age": [25, 28, 24, 28, 30],
    "City": ["Kolkata", "Delhi", "Mumbai", "Kolkata", "Pune"]
}

df = pd.DataFrame(data)
print(df)

print(df.shape)

print(df.head(2))

print(df.tail(2))

print(df[2:5])

print(df.columns)

print(df.Name)

print(df['Name'])