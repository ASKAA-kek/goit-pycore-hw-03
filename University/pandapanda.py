#Task 4 https://archive-beta.ics.uci.edu/dataset/275/bike+sharing+dataset
#•  Open hour.csv.(1 point) 
#•  Filter rows where workingday == 1.(2 points) 
#•  Create a new column TotalUsers = casual + registered.(2 points) 
#•  Find the average TotalUsers for each season using groupby().(2 points) 
#•  Save the results as output.csv.(1 point)

import pandas as pd

df = pd.read_csv('/Users/askaa/Downloads/bike+sharing+dataset/hour.csv')
filtered = df[df['workingday'] ==1].copy()
filtered['TotalUsers'] = filtered['casual'] + filtered['registered']
result = filtered.groupby('season')['TotalUsers'].mean().reset_index()
result.to_csv('/Users/askaa/Downloads/bike+sharing+dataset/output.csv')
