# Self-Assessment
# 1. A boolean filter checks a condition for each row and keeps only the
#    rows where the condition is True. For example, it can keep only South orders.
# 2. df["revenue"] returns a Series, which is one-dimensional.
#    df[["revenue"]] returns a DataFrame, which is two-dimensional.
#    The difference matters when a method expects a Series or a DataFrame.
# 3. I would choose pandas because I can run the same script on an updated
#    CSV without repeating the filtering and sorting steps manually in Excel.

import pandas as pd

# Exercise 1
df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2
south = df[df["region"] == "South"]
print(len(south))
print(south.head())

# Exercise 3
print(df.sort_values("revenue", ascending=False).head(5))

# Exercise 4
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())

# Exercise 5
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print(df["per_unit"].mean())

# Exercise 6
print(df["region"].unique())
print(df["region"].value_counts())

# Exercise 7
selected = df[["region", "product", "revenue"]]
print(selected.shape)

# Exercise 8
df.to_csv("data/explored.csv", index=False)
