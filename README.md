# 📊 Sales Insight Dashboard for Retail Store using Python, SQL & Flask

##  Project Overview

This project is a complete end-to-end **Sales Data Analytics System** built for a retail store. It analyzes sales data to generate meaningful business insights such as product performance, customer behavior, and monthly trends.

The project includes:
- Data Cleaning & Preprocessing
- Exploratory Data Analysis (EDA)
- Database Integration using SQLite
- SQL-based analytics
- Interactive Flask Dashboard 

---

##  Objectives

- Extract and clean raw retail sales data
- Perform data analysis using Python (Pandas, NumPy)
- Store and manage data using SQLite database
- Run SQL queries for business insights
- Visualize data using Matplotlib & Seaborn
- Build an interactive Flask dashboard

---

##  Technologies Used

- Python 
- Pandas & NumPy
- Matplotlib & Seaborn
- SQLite (Database)
- Flask (Web Framework)
- HTML & CSS (Frontend)
- Jupyter Notebook

---

##  Dataset Information

The dataset contains retail transaction details:

- Transaction ID
- Date
- Customer ID
- Gender
- Age
- Product Category
- Quantity
- Price per Unit
- Total Amount
- Month

---

##  Data Cleaning & Preprocessing

- Handled missing values
- Removed duplicate records
- Converted date column into datetime format
- Created additional features like Month column
- Standardized categorical values

---

##  Database Integration (SQLite)

The cleaned dataset is stored in an SQLite database.

### Database Features:
- Table Name: `sales`
- Stored using `sqlite3` and Pandas
- Enables SQL-based analysis

### Example:
```python
import sqlite3
conn = sqlite3.connect("sales.db")
df.to_sql("sales", conn, if_exists="replace", index=False)
