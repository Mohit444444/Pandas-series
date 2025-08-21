# 
import pandas as pd 

df = pd.read_csv("Youth Tobacco Survey In Indian States.csv")

# print(df.head())
# print(df.tail())

# policy = df['Aware_Board_Policy']
# print(policy)

Aware_policy = df[(df['Aware_Board_Policy'] > 80)]
print('this is the Aware Board Policy which are greater thrn 60')
print(Aware_policy)

