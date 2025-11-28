
import pyodbc
import pandas as pd
import matplotlib.pyplot as plt


conn = pyodbc.connect(
    "Driver={ODBC Driver 17 for SQL Server};"
    "Server=localhost;"
    "Database=NORTHWND;"
    "Trusted_Connection=yes;"
)

print("Connected to SQL Server successfully!")



def load_view(view_name):
    query = f"SELECT * FROM {view_name};"
    df = pd.read_sql(query, conn)
    print(f"[OK] Loaded: {view_name}")
    return df



df_kpis              = load_view("vw_Basic_KPIs")
df_monthly_revenue   = load_view("vw_Revenue_Monthly")
df_customers_country = load_view("vw_Customers_By_Country")
df_aov_country       = load_view("vw_AOV_By_Country")
df_products_status   = load_view("vw_Products_Status")
df_orders_employee   = load_view("vw_Orders_By_Employee")
df_shippers_usage    = load_view("vw_Shippers_Usage")
df_top_customers     = load_view("vw_Top_Customers")
df_discount_segment  = load_view("vw_DiscountRevenueSegment")
df_top5_categories   = load_view("vw_Top5_CategoriesRevenue")




# ------------- 1) Monthly Revenue Trend ---------------------
plt.figure(figsize=(12, 6))

df = df_monthly_revenue.copy()
df["Date"] = pd.to_datetime(df["Sales_Year"].astype(str) + "-" +
                            df["Sales_Month"].astype(str) + "-01")

plt.plot(df["Date"], df["Monthly_Revenue"], linewidth=2)
plt.title("Monthly Revenue Trend", fontsize=15)
plt.xlabel("Date")
plt.ylabel("Revenue")
plt.grid(True, linestyle="--", linewidth=0.5)
plt.tight_layout()
plt.show()


# ------------- 2) Customers By Country ----------------------
plt.figure(figsize=(12, 6))

df = df_customers_country.copy()
plt.bar(df["Country"], df["Number_Of_Customers"])
plt.title("Customers Distribution by Country", fontsize=15)
plt.xlabel("Country")
plt.ylabel("Customers Count")
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", linewidth=0.5)
plt.tight_layout()
plt.show()


# ------------- 3) AOV Per Country ---------------------------
plt.figure(figsize=(12, 6))

df = df_aov_country.sort_values("AOV_Per_Country", ascending=False)
plt.bar(df["ShipCountry"], df["AOV_Per_Country"])
plt.title("Average Order Value Per Country", fontsize=15)
plt.xlabel("Country")
plt.ylabel("AOV")
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", linewidth=0.5)
plt.tight_layout()
plt.show()


# ------------- 4) Orders Per Employee -----------------------
plt.figure(figsize=(12, 6))

df = df_orders_employee.sort_values("Orders_Handled")
plt.barh(df["Employee_Name"], df["Orders_Handled"])
plt.title("Orders Handled Per Employee", fontsize=15)
plt.xlabel("Orders Count")
plt.ylabel("Employee")
plt.grid(axis="x", linestyle="--", linewidth=0.5)
plt.tight_layout()
plt.show()


# ------------- 5) Shippers Usage ----------------------------
plt.figure(figsize=(10, 6))

df = df_shippers_usage.copy()
plt.bar(df["Shipper_Name"], df["Total_Shipments"])
plt.title("Shippers Usage", fontsize=15)
plt.xlabel("Shipper")
plt.ylabel("Total Shipments")
plt.xticks(rotation=30)
plt.grid(axis="y", linestyle="--", linewidth=0.5)
plt.tight_layout()
plt.show()


# ------------- 6) Product Status ----------------------------
plt.figure(figsize=(10, 6))

df = df_products_status.copy()
plt.bar(df["ProductName"], df["UnitsInStock"])
plt.title("Products Requiring Attention", fontsize=15)
plt.xlabel("Product")
plt.ylabel("Units in Stock")
plt.xticks(rotation=75)
plt.grid(axis="y", linestyle="--", linewidth=0.5)
plt.tight_layout()
plt.show()


# ------------- 7) Top Customers -----------------------------
plt.figure(figsize=(12, 6))

df = df_top_customers.sort_values("Total_Revenue_Generated", ascending=False)
plt.bar(df["CompanyName"], df["Total_Revenue_Generated"])
plt.title("Top Revenue-Generating Customers", fontsize=15)
plt.xlabel("Customer")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", linewidth=0.5)
plt.tight_layout()
plt.show()


plt.figure(figsize=(10, 6))
df = df_discount_segment.copy()
plt.bar(df["Discount_Segment"], df["Revenue_From_Segment"], color='green')
plt.title("Revenue by Discount Segment", fontsize=15)
plt.xlabel("Discount Segment")
plt.ylabel("Revenue")
plt.grid(axis="y", linestyle="--", linewidth=0.5)
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 6))
df = df_top5_categories.copy()
plt.bar(df["CategoryName"], df["Category_Revenue"], color='purple')
plt.title("Top 5 Categories by Revenue", fontsize=15)
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.grid(axis="y", linestyle="--", linewidth=0.5)
plt.tight_layout()
plt.show()





# ------------- 8) KPIs Table (print only) -------------------
print("\n================ BASIC KPIs ================\n")
print(df_kpis)
print("\n===========================================\n")

