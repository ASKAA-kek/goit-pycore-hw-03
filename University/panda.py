import pandas as pd 

df = pd.read_excel('/Users/askaa/Downloads/mid term exam/Online_Retail_Austria.xlsx')
filtered = df[df['Quantity'] < 0].copy()
filtered['Total Price'] = filtered['Quantity'] * filtered['Unit Ptice']
result = filtered.groupby('CustomerID')['Total Price'].sum().reset_index()
result.to_csv("/Users/askaa/Downloads/mid term exam/output.csv", index=False)
