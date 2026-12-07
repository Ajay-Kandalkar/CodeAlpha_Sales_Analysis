import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_excel("Online Retail.xlsx")

# Display first 5 rows
print(df.head())

# ---------Display dataset information-------------
print("\n Dataset Information :")
df.info()

# Display total rows and columns
print("\n Dataset Shape :")
print(df.shape)

# Missing values
print("\n Missing Values :")
print(df.isnull().sum())
print("----------------------------------")

# ---------Statistical summary------------
print("\n Statistical Summary :")
print(df.describe())

# Duplicates record
print("\n Duplicate Records :")
print(df.duplicated().sum())

# Check Negative values
print("\n Negative Quantity Records :")
print((df["Quantity"] < 0).sum())

print("\n Negative Unitprice Records :")
print((df["UnitPrice"] < 0).sum())

# # Display Negative UnitPrice Records
print("\nNegative UnitPrice Records:")
print(df[df["UnitPrice"] < 0])

# ---------Calculate Total Sales------------

# Calculate Sales
df["Sales"] = df["Quantity"] * df["UnitPrice"]

# # Display First 10 Records
print("\nSales Column:")
print(df[["Description", "Quantity", "UnitPrice", "Sales"]].head(10))

# # Calculate Total Sales
print("\nTotal Sales:")
print(df["Sales"].sum())

# ----------Monthly sales analysis------------
df["Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)


# Monthly Sales Graph--------
plt.figure(figsize=(12, 6))

monthly_sales.plot(kind="bar")

plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# --------Country-wise Sales Analysis------------
country_sales = df.groupby("Country")["Sales"].sum()

# Sort Sales in Descending Order
country_sales = country_sales.sort_values(ascending=False)

print("\nTop 10 Countries by Sales:")
print(country_sales.head(10))

# Top 10 Countries Sales Graph-------

top_10_countries = country_sales.head(10)

plt.figure(figsize=(10, 6))

top_10_countries.plot(kind="barh")

plt.title("Top 10 Countries by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Country")

plt.gca().invert_yaxis()

plt.tight_layout()
plt.show()

# -------Top 10 Best-Selling Products Analysis-------

product_sales = df.groupby("Description")["Quantity"].sum()

product_sales = product_sales.sort_values(ascending=False)

print("\nTop 10 Best-Selling Products:")
print(product_sales.head(10))

# Top 10 Products Graph---------

top_10_products = product_sales.head(10)

plt.figure(figsize=(12, 7))

top_10_products.plot(kind="barh")

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Quantity Sold")
plt.ylabel("Product Name")

plt.gca().invert_yaxis()

plt.tight_layout()
plt.show()

# -------Cancelled Orders Analysis---------

cancelled_orders = df[
    df["InvoiceNo"].astype(str).str.startswith("C")
]

print("\nTotal Cancelled Records:")
print(len(cancelled_orders))

print("\nTotal Cancelled Invoices:")
print(cancelled_orders["InvoiceNo"].nunique())

# Total Cancelled Quantity

total_cancelled_quantity = cancelled_orders["Quantity"].abs().sum()

print("\nTotal Cancelled Quantity:")
print(total_cancelled_quantity)

# -------Top 10 customers by sales-------

customer_sales = df.groupby("CustomerID")["Sales"].sum()

customer_sales = customer_sales.sort_values(ascending=False)

print("\n Top 10 customers by sales :")
print(customer_sales.head(10))

# Top 10 Customers Sales Graph-------

top_10_customers = customer_sales.head(10)

plt.figure(figsize=(10, 6))
top_10_customers.plot(kind="bar")

plt.title("Top 10 Customers by Sales")
plt.xlabel("Customer ID")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()

# Data Cleaning - Missing Values Analysis

print("\nMissing Values Analysis:")
print(df.isnull().sum())

print("\nMissing Values Percentage:")
print((df.isnull().sum() / len(df)) * 100)

# Data Cleaning - Duplicate record Analysis

duplicate_rows = df[df.duplicated()]
print("\nDuplicate Records:")
print(duplicate_rows.head(10))

print("\nTotal Duplicate Records:")
print(len(duplicate_rows))

# -------Removing Duplicate Records--------

df_cleaned = df.drop_duplicates()

print("\nOriginal Dataset Shape:")
print(df.shape)

print("\nCleaned Dataset Shape:")
print(df_cleaned.shape)

print("\nRemaining Duplicate Records:")
print(df_cleaned.duplicated().sum())

# CustomerID Missing Records Analysis

missing_customer = df_cleaned[df_cleaned["CustomerID"].isnull()]

print("\nRecords with Missing CustomerID:")
print(missing_customer.head(10))

print("\nTotal Records with Missing CustomerID:")
print(len(missing_customer))

# Description Missing Values Analysis

missing_description = df_cleaned[df_cleaned["Description"].isnull()]

print("\nRecords with Missing Description:")
print(missing_description.head(10))

print("\nTotal Records with Missing Description:")
print(len(missing_description))

# Final Cleaned Dataset

print("\nFinal Cleaned Dataset Information:")
df_cleaned.info()

print("\nFinal Dataset Shape:")
print(df_cleaned.shape)

print("\nMissing Values After Cleaning:")
print(df_cleaned.isnull().sum())

# Creating Sales and Month Columns in Cleaned Dataset

df_cleaned ["Sales"] = df_cleaned["Quantity"] * df_cleaned["UnitPrice"]
df_cleaned ["Month"] = df_cleaned["InvoiceDate"].dt.to_period("M")

print("\nCleaned Dataset with Sales and Month :")
print(df_cleaned.head())

print("\nUpdated Dataset Shape :")
print(df_cleaned.shape)

# Negative Values Analysis
print("\nNegative Quantity Records :")
print((df_cleaned["Quantity"] < 0).sum())

print("\nNegative UnitPrice Records :")
print((df_cleaned["UnitPrice"] < 0).sum())

# Negative Quantity and Cancelled Orders Comparison
negative_quantity = df_cleaned[
    df_cleaned["Quantity"] < 0
]

cancelled_negative = negative_quantity[
    negative_quantity["InvoiceNo"].astype(str).str.startswith("C")
]

print("\nTotal Negative Quantity Records:")
print(len(negative_quantity))

print("\nNegative Quantity Records in Cancelled Orders:")
print(len(cancelled_negative))

print("\nNegative Quantity Records Not Marked as Cancelled:")
print(len(negative_quantity) - len(cancelled_negative))

# Negative UnitPrice Records Analysis

negative_price = df_cleaned[
    df_cleaned["UnitPrice"] < 0
]

print("\nNegative UnitPrice Records:")
print(negative_price)

print("\nTotal Negative Price Records:")
print(len(negative_price))

# Final Sales Analysis
total_sales_cleaned = df_cleaned["Sales"].sum()
print("\nTotal Sales After Cleaning :")
print(total_sales_cleaned)

# -------Final Monthly Sales Analysis---------
monthly_sales_cleaned = df_cleaned.groupby("Month")["Sales"].sum()

print("\nMonthly Sales After Cleaning:")
print(monthly_sales_cleaned)

print("\nHighest Sales Month:")
print(monthly_sales_cleaned.idxmax())

print("\nHighest Monthly Sales:")
print(monthly_sales_cleaned.max())

# Monthly Sales Graph After Cleaning --------

plt.figure(figsize=(12, 6))

monthly_sales_cleaned.plot(kind="bar")

plt.title("Monthly Sales Analysis After Cleaning")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -------- Cleaned Dataset Country-wise Sales Analysis --------

country_sales_cleaned = df_cleaned.groupby("Country")["Sales"].sum()

country_sales_cleaned = country_sales_cleaned.sort_values(
    ascending=False
)

print("\nCountry-wise Sales After Cleaning:")
print(country_sales_cleaned.head(10))

# Top 10 Countries Graph After Cleaning --------

top_10_countries_cleaned = country_sales_cleaned.head(10)

plt.figure(figsize=(10, 6))

top_10_countries_cleaned.plot(kind="barh")

plt.title("Top 10 Countries by Sales After Cleaning")
plt.xlabel("Total Sales")
plt.ylabel("Country")

plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

# -------- Top 10 Products After Cleaning --------

product_sales_cleaned = df_cleaned.groupby("Description")["Quantity"].sum()

product_sales_cleaned = product_sales_cleaned.sort_values(
    ascending=False
)

print("\nTop 10 Products After Cleaning:")
print(product_sales_cleaned.head(10))

# Top 10 Products Graph After Cleaning --------

top_10_products_cleaned = product_sales_cleaned.head(10)

plt.figure(figsize=(12, 7))

top_10_products_cleaned.plot(kind="barh")

plt.title("Top 10 Best-Selling Products After Cleaning")
plt.xlabel("Quantity Sold")
plt.ylabel("Product Name")

plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()

# -------- Top 10 Customers After Cleaning --------

customer_sales_cleaned = df_cleaned.groupby("CustomerID")["Sales"].sum()

customer_sales_cleaned = customer_sales_cleaned.sort_values(
    ascending=False
)

print("\nTop 10 Customers After Cleaning:")
print(customer_sales_cleaned.head(10))

# Top 10 Customers Graph After Cleaning --------

# Get Top 10 Customers
top_10_customers_cleaned = customer_sales_cleaned.head(10)

# Convert Customer IDs into Integer and String
top_10_customers_plot = top_10_customers_cleaned.copy()

top_10_customers_plot.index = (
    top_10_customers_plot.index.astype(int).astype(str)
)

# Create Bar Graph
plt.figure(figsize=(10, 6))

top_10_customers_plot.plot(kind="bar")

# Add Graph Title and Labels
plt.title("Top 10 Customers by Sales After Cleaning")
plt.xlabel("Customer ID")
plt.ylabel("Total Sales")

# Rotate X-axis Labels
plt.xticks(rotation=45)

# Adjust Layout
plt.tight_layout()

# Display Graph
plt.show()