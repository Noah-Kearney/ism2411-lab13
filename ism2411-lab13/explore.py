import pandas as pd

print("--- Exercise 1 ---")

df = pd.read_csv("data/retail_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)


print("--- Exercise 2 ---")

south = df[df["region"] == "South"]

print(len(south))
print(south.head())


print("--- Exercise 3 ---")

top_five = df.sort_values("revenue", ascending=False).head(5)

print(top_five)


print("--- Exercise 4 ---")

big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]

print(len(big_south))
print(big_south.head())


print("--- Exercise 5 ---")

df["per_unit"] = df["revenue"] / df["quantity"]

print(df.head())

mean_price = df["per_unit"].mean()

print(f"Mean per-unit price: ${mean_price:.2f}")


print("--- Exercise 6 ---")

print(df["region"].unique())
print(df["region"].value_counts())


print("--- Exercise 7 ---")

selected_columns = df[["region", "product", "revenue"]]

print(selected_columns.shape)


print("--- Exercise 8 ---")

df.to_csv("data/explored.csv", index=False)

print("explored.csv has been created.")
