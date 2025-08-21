import pandas as pd 

data = {
    "Name": ['rahul', 'mohan', 'sohan', 'priti', 'rohini', 'hema'],
    "Age": [23, 22, 24, 21, 20, 23,],
    "Salary": [5000, 4000, 5500, 4200, 6000, 4500]
}

df = pd.DataFrame(data)
# print(df)
# access the single column
print("print name")
name = df['Name']
print(name)

# access the multiple column
print("\nSubset of name and age")
subset = df[["Name", "Age"]]
print(subset)

# conditional oeration in pandas
filtered = df[(df['Age'] > 23) | (df['Salary'] > 4500)]
print('\npeople whose age are greater then 20 as well as salary above the 4500')
print(filtered)
