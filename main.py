import os
import pandas as pd

base_dir = os.path.dirname(os.path.abspath(__file__))
customers_file = os.path.join(base_dir, "Data", "customers.csv")
sales_august_file = os.path.join(base_dir, "Data", "sales_august.csv")
country_summary_file = os.path.join(base_dir, "Data", "country_sales_summary.csv")
cleaned_file = os.path.join(base_dir, "Data", "cleaned_sales.csv")
global_summary_file = os.path.join(base_dir, "Data", "global_summary.csv")
inventory_august_file = os.path.join(base_dir, "Data", "inventory_august.csv")

df_customers = pd.read_csv(customers_file)
df_sales = pd.read_csv(sales_august_file)
df_inventory = pd.read_csv(inventory_august_file)

merged_df = pd.merge(df_customers, df_sales, how = "left")

merged_df = merged_df[merged_df["Age"] > 30]

merged_df["TotalValue"] = merged_df["Quantity"] * merged_df["Price"]

RevenuePerCountry = merged_df.groupby("Country").agg(RevenuePerCountry = ("TotalValue", "sum"))


print(merged_df)
