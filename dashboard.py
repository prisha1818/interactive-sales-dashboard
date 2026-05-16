# ==============================
# IMPORT LIBRARIES
# ==============================

import pandas as pd
import numpy as np

import matplotlib.pyplot as plt
import seaborn as sns

import plotly.express as px

# ==============================
# LOAD DATASET
# ==============================

df = pd.read_csv("sales_data.csv")

# ==============================
# DATA CLEANING
# ==============================

df['Date'] = pd.to_datetime(df['Date'])

print(df.head())

# ==============================
# SET STYLE
# ==============================

sns.set_style("whitegrid")

plt.rcParams['figure.figsize'] = (10,6)

# ==============================
# VISUALIZATION 1
# SALES TREND
# ==============================

daily_sales = df.groupby('Date')['Total_Sales'].sum().reset_index()

plt.figure(figsize=(12,6))

sns.lineplot(
    x='Date',
    y='Total_Sales',
    data=daily_sales,
    marker='o'
)

plt.title("Daily Sales Trend")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("visualizations/sales_trend.png")

plt.show()

# ==============================
# VISUALIZATION 2
# PRODUCT PERFORMANCE
# ==============================

product_sales = df.groupby('Product')['Total_Sales'].sum().reset_index()

plt.figure(figsize=(10,6))

sns.barplot(
    x='Product',
    y='Total_Sales',
    data=product_sales
)

plt.title("Product Performance")

plt.tight_layout()

plt.savefig("visualizations/product_performance.png")

plt.show()

# ==============================
# VISUALIZATION 3
# BOXPLOT
# ==============================

plt.figure(figsize=(10,6))

sns.boxplot(
    x='Product',
    y='Price',
    data=df
)

plt.title("Price Distribution by Product")

plt.tight_layout()

plt.savefig("visualizations/boxplot.png")

plt.show()

# ==============================
# VISUALIZATION 4
# HEATMAP
# ==============================

corr = df[['Quantity', 'Price', 'Total_Sales']].corr()

plt.figure(figsize=(8,6))

sns.heatmap(
    corr,
    annot=True,
    cmap='coolwarm'
)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig("visualizations/heatmap.png")

plt.show()

# ==============================
# VISUALIZATION 5
# REGION SALES PIE CHART
# ==============================

region_sales = df.groupby('Region')['Total_Sales'].sum()

plt.figure(figsize=(8,8))

plt.pie(
    region_sales,
    labels=region_sales.index,
    autopct='%1.1f%%'
)

plt.title("Region-wise Sales Distribution")

plt.savefig("visualizations/region_piechart.png")

plt.show()

# ==============================
# VISUALIZATION 6
# INTERACTIVE PLOTLY CHART
# ==============================

fig = px.scatter(
    df,
    x='Quantity',
    y='Total_Sales',
    color='Product',
    hover_data=['Region', 'Price'],
    title='Interactive Sales Dashboard'
)

fig.write_html("visualizations/interactive_dashboard.html")

fig.show()

# ==============================
# MULTI-PLOT DASHBOARD
# ==============================

fig, axes = plt.subplots(2, 2, figsize=(16,12))

# Sales Trend
sns.lineplot(
    x='Date',
    y='Total_Sales',
    data=daily_sales,
    ax=axes[0,0]
)

axes[0,0].set_title("Sales Trend")

# Product Sales
sns.barplot(
    x='Product',
    y='Total_Sales',
    data=product_sales,
    ax=axes[0,1]
)

axes[0,1].set_title("Product Performance")

# Heatmap
sns.heatmap(
    corr,
    annot=True,
    cmap='coolwarm',
    ax=axes[1,0]
)

axes[1,0].set_title("Heatmap")

# Boxplot
sns.boxplot(
    x='Product',
    y='Price',
    data=df,
    ax=axes[1,1]
)

axes[1,1].set_title("Price Distribution")

plt.tight_layout()

plt.savefig("visualizations/dashboard.png")

plt.show()

print("Dashboard Created Successfully!")
