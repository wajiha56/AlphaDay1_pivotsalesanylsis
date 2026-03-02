import pandas as pd

df = pd.read_csv("sales_data.csv")
print(df)

pivot_table = df.pivot_table(
    values="Sales",
    index="Region",
    columns="Category",
    aggfunc="sum"
)

print("\nPivot Table (Sales by Region & Category):")
print(pivot_table)

def profit_status(profit):
    if profit > 5000:
        return "High Margin"
    elif profit < 0:
        return "Review Required"
    else:
        return "Normal"

df["Status"] = df["Profit"].apply(profit_status)

print("\nData with Status Column:")
print(df)

top_product = df.groupby("Product")["Profit"].sum().idxmax()
print("\nTop Profit Product:")
print(top_product)

