# ============================================
# Future Interns - Task 1
# Business Sales Performance Analytics
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# --- 1. Load Data ---
df = pd.read_csv('sales_data.csv')
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.strftime('%b %Y')
df['Month_Num'] = df['Date'].dt.to_period('M')

print("Data Loaded!")
print(df.head())
print(f"Shape: {df.shape}")
print(f"Null Values:\n{df.isnull().sum()}")

# --- 2. KPI Summary ---
total_revenue = df['Total_Revenue'].sum()
total_orders  = df['Order_ID'].count()
total_units   = df['Units_Sold'].sum()
avg_order_val = total_revenue / total_orders

print("\n===== KPI SUMMARY =====")
print(f"Total Revenue   : Rs.{total_revenue:,.0f}")
print(f"Total Orders    : {total_orders}")
print(f"Total Units     : {total_units}")
print(f"Avg Order Value : Rs.{avg_order_val:,.0f}")

sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 5)

# --- 3. Monthly Revenue Trend ---
monthly = df.groupby('Month_Num')['Total_Revenue'].sum().reset_index()
monthly['Month_Num'] = monthly['Month_Num'].astype(str)

plt.figure()
sns.lineplot(data=monthly, x='Month_Num', y='Total_Revenue',
             marker='o', color='royalblue', linewidth=2.5)
plt.title('Monthly Revenue Trend', fontsize=14, fontweight='bold')
plt.xlabel('Month')
plt.ylabel('Total Revenue (Rs.)')
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig('monthly_revenue_trend.png', dpi=150)
plt.show()
print("Chart 1 Saved!")

# --- 4. Top Products by Revenue ---
product_rev = df.groupby('Product')['Total_Revenue'].sum()\
                .sort_values(ascending=False).reset_index()

plt.figure()
sns.barplot(data=product_rev, x='Total_Revenue', y='Product', palette='Blues_r')
plt.title('Top Products by Revenue', fontsize=14, fontweight='bold')
plt.xlabel('Total Revenue (Rs.)')
plt.ylabel('Product')
plt.tight_layout()
plt.savefig('top_products.png', dpi=150)
plt.show()
print("Chart 2 Saved!")

# --- 5. Category Revenue Pie Chart ---
cat_rev = df.groupby('Category')['Total_Revenue'].sum().reset_index()

plt.figure(figsize=(6, 6))
plt.pie(cat_rev['Total_Revenue'], labels=cat_rev['Category'],
        autopct='%1.1f%%', colors=['#4C72B0','#DD8452'],
        startangle=90, textprops={'fontsize': 13})
plt.title('Revenue by Category', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('category_revenue.png', dpi=150)
plt.show()
print("Chart 3 Saved!")

# --- 6. Regional Performance ---
region_rev = df.groupby('Region')['Total_Revenue'].sum()\
               .sort_values(ascending=False).reset_index()

plt.figure()
sns.barplot(data=region_rev, x='Region', y='Total_Revenue', palette='Set2')
plt.title('Revenue by Region', fontsize=14, fontweight='bold')
plt.xlabel('Region')
plt.ylabel('Total Revenue (Rs.)')
plt.tight_layout()
plt.savefig('regional_revenue.png', dpi=150)
plt.show()
print("Chart 4 Saved!")

# --- 7. Customer Segment ---
seg_rev = df.groupby('Customer_Segment')['Total_Revenue'].sum()\
            .sort_values(ascending=False).reset_index()

plt.figure()
sns.barplot(data=seg_rev, x='Customer_Segment', y='Total_Revenue', palette='Purples_r')
plt.title('Revenue by Customer Segment', fontsize=14, fontweight='bold')
plt.xlabel('Segment')
plt.ylabel('Total Revenue (Rs.)')
plt.tight_layout()
plt.savefig('customer_segment.png', dpi=150)
plt.show()
print("Chart 5 Saved!")

print("\nAnalysis Complete! All 5 charts saved.")
print("Next: Import sales_data.csv in Power BI!")