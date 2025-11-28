Northwind Business Data Analysis 📊

Business Goal 🎯
The main objective of this analysis is to extract clear and actionable insights from the Northwind database to help the company make better decisions in sales, customer management, product inventory, and employee performance. 💼📈

Steps Performed 🛠

Data Cleaning & Preprocessing 🧹

Checked for missing values, duplicates, and data consistency across key tables: Customers, Orders, Order Details, Products, Categories, Employees, Shippers, Suppliers. ✅

Filled missing values (e.g., Region, PostalCode, Fax) with default or placeholder values. 📝

Standardized categorical data (Country, City, ContactTitle, ProductName, CategoryName). 🎨

Validated numeric fields (e.g., UnitPrice, Quantity, Freight) and handled outliers using standard deviation rules. 🔢

Ensured data integrity (e.g., ShippedDate after OrderDate, Discount within 0–1). 🔒

Exploratory Data Analysis (EDA) 🔍

Descriptive Analysis 📈

Total Orders: 830 | Total Revenue: $1,265,793.04 | Operational Period: 671 days. 🛒

USA has the highest number of customers; 97% of registered customers are active. 🇺🇸

Average product price: $82.87; most products are in Confections, Beverages, Condiments. 💰

Identified products that are Out of Stock or Discontinued. ⚠️

Average shipping time per country; fastest countries: Finland and Canada. 🚚

Employee activity: top employee in order handling: Margaret Peacock. 👩‍💼

Shipper usage: most used is United Package. 📦

Predictive Analysis 📊

Monthly revenue trends highlight peaks in April, July, and October 1997. 📅

Average Order Value per country: highest in Austria. 💳

Revenue by discount segment: highest revenue comes from No Discount, indicating a strong VIP customer base. 💸

Top 10 revenue-generating customers: QUICK STOP ranks first. 🏆

Top 5 product categories by revenue: Beverages leads. 🍹

SQL Views Created for Visualization 🖥
Created several SQL views for easier analysis and visualization:
vw_Basic_KPIs, vw_Revenue_Monthly, vw_Customers_By_Country, vw_AOV_By_Country, vw_Products_Status, vw_Orders_By_Employee, vw_Shippers_Usage, vw_Top_Customers, vw_DiscountRevenueSegment, vw_Top5_CategoriesRevenue 📊

Python Integration 🐍
The SQL views were used in Python for visualization, dashboard creation, and detailed trend analysis using libraries like pandas, matplotlib, and seaborn. 📈🎨

Key Insights 💡

Revenue peaks align with seasonal trends in 1997. 🌟

USA dominates in customer count 🇺🇸, Austria in average order value 🇦🇹.

No-discount transactions yield the highest revenue — highlighting loyal VIP customers. 💳

Product and category management can be optimized using stock and revenue insights. 📦

Employee and shipper performance is measurable and actionable. 👩‍💼

url : (https://www.linkedin.com/in/youssef-mahmoud-63b243361?lipi=urn%3Ali%3Apage%3Ad_flagship3_profile_view_base_contact_details%3BCEsf4TFgRBehR1rvBo2Obw%3D%3D)
