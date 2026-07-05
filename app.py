import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

st.title("Retail Sales Analytics Dashboard")

# Load Dataset
df = pd.read_csv("Dmart_Chhatrapati_Sambhajinagar.csv", encoding="latin1")

# Show Data
st.subheader("Dataset Preview")
st.dataframe(df.head())

# KPIs
total_sales = np.round(df["Sales"].sum(), 2)
total_profit = np.round(df["Profit"].sum(), 2)
total_orders = df["Order ID"].nunique()

col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"₹{total_sales:,.0f}")
col2.metric("Total Profit", f"₹{total_profit:,.0f}")
col3.metric("Total Orders", total_orders)

# Sales by Category
st.subheader("Sales by Category")
category_sales = df.groupby("Category")["Sales"].sum().reset_index()

fig, ax = plt.subplots()
sns.barplot(data=category_sales, x="Category", y="Sales", ax=ax)
st.pyplot(fig)

# Profit by Category
st.subheader("Profit by Category")
fig2, ax2 = plt.subplots()
sns.barplot(data=df, x="Category", y="Profit", ax=ax2)
st.pyplot(fig2)

# Top 10 Products by Sales
st.subheader("Top 10 Products by Sales")
top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig3, ax3 = plt.subplots(figsize=(8,5))
top_products.plot(kind="bar", ax=ax3)
plt.xticks(rotation=45, ha="right")
st.pyplot(fig3)

# Region-wise Sales
st.subheader("Region Wise Sales")
region_sales = df.groupby("Region")["Sales"].sum()

fig4, ax4 = plt.subplots()
region_sales.plot(kind="pie", autopct="%1.1f%%", ax=ax4)
ax4.set_ylabel("")
st.pyplot(fig4)

st.success("Retail Sales Analytics Dashboard Created Successfully!")