import pandas as pd

df = pd.read_csv('aocDay1.txt',header=None,names=['values'])

top3=df['values'].value_counts().head(3)
least3=df['values'].value_counts().tail(3)

print(f"Top 3:\n{top3}\n\nBottom 3:\n{least3}")

