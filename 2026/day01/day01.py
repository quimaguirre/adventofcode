import math
import pandas as pd

df = pd.read_csv('input.txt', header=None)
counts = df.value_counts().rename_axis('ID').reset_index(name='Count').sort_values(["Count"], ascending=False)

print(counts.head())
top3_ids = counts.head(3)["ID"].tolist()
result1 = math.prod(top3_ids)
print(f"Top 3 IDs: {top3_ids}. Multiplication: {result1}")

print(counts.tail())
bot3_ids = counts.tail(3)["ID"].tolist()
result2 = math.prod(bot3_ids)
print(f"Bottom 3 IDs: {bot3_ids}. Multiplication: {result2}")
