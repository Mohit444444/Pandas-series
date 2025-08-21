import pandas as pd 

data = {
    "Name": ['rohan', 'mohan', 'sohan', 'lakshay', 'imanshu'],
    "Age": [20, 22, 21, 23, 20],
    "City": ['berla', 'bemetara', 'nagpur', 'patora', 'bhilai']
}

df = pd.DataFrame(data)
print(df)
# df.to_csv("output.xlxs", index=False)
print(df.info())

age = df['Age']
print(age)