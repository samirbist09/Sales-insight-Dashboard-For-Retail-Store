from flask import Flask, render_template
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

app = Flask(__name__)

# DATABASE CONNECTION
def get_data():
    conn = sqlite3.connect("sales.db")
    df = pd.read_sql("SELECT * FROM sales", conn)
    conn.close()
    return df


@app.route("/")
def index():
    df = get_data()

    # -------------------
    # TOTAL SALES
    total_sales = df["Total Amount"].sum()

    # -------------------
    # CATEGORY SALES
    category_sales = df.groupby("Product Category")["Total Amount"].sum()

    plt.figure(figsize=(6,4))
    category_sales.plot(kind="bar")
    plt.title("Category Sales")
    plt.tight_layout()
    plt.savefig("static/chart1.png")
    plt.close()

    # -------------------
    # MONTHLY SALES
    df["Date"] = pd.to_datetime(df["Date"])
    df["Month"] = df["Date"].dt.month_name()

    monthly_sales = df.groupby("Month")["Total Amount"].sum()

    plt.figure(figsize=(6,4))
    monthly_sales.plot(marker="o")
    plt.title("Monthly Sales Trend")
    plt.tight_layout()
    plt.savefig("static/chart2.png")
    plt.close()

    return render_template(
        "index.html",
        total_sales=total_sales
    )


if __name__ == "__main__":
    app.run(debug=True)