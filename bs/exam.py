import pandas as pd


df = pd.read_csv('/Users/askaa/Downloads/mid term/reviews.csv')
avg_score_by_platform = df.groupby('platform')['score'].mean()
print("Average Score by Platform:")
print(avg_score_by_platform)
df['Word_Count'] = df['review_text'].fillna('').astype(str).str.split().str.len()
df['Weighted_Score'] = df['Word_Count'] * df['score']
filtered_df = df[(df['score'] >= 7) & (df['Word_Count'] >= 20)]
filtered_df.to_excel('/Users/askaa/Downloads/mid term/reviews_analysis.xsls', index=False)