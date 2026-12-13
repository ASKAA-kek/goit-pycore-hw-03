import pandas as pd

df = pd.read_excel("/Users/askaa/Downloads/mid term exam/Online_Retail_Austria.xlsx")
filtered = df[df["Quantity"] < 0].copy()
filtered["Total price"] = filtered["Quantity"] * filtered["UnitPrice"]
result = filtered.groupby("CustomerID")["Total price"].sum().reset_index()
result.to_csv("/Users/askaa/Downloads/mid term exam/output.csv", index=False)
