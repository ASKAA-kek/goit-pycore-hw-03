#Open bank.csv.(1 point) 
#•  Filter rows where age >= 40.(2 points) 
#•  Create a new column Balance_K = balance / 1000.(2 points) 
#•  Find the average Balance_K for each job using groupby().(2 points) 
#•  Save the results as output.csv.(1 point)

import pandas as pd

df = pd.read_csv('/Users/askaa/Downloads/bike+sharing+dataset/bank.csv')
filtered = df[df['age'] >= 40].copy()
filtered['Balance_K']= filtered['balance'] / 1000
result = filtered.groupby('job')['Balance_K'].mean()
result.to_csv('/Users/askaa/Downloads/bike+sharing+dataset/output.csv'), index=False