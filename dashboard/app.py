import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page config
st.set_page_config(page_title="Delivery Performance Dashboard", layout="wide")

# Title
st.title("📦 Last Mile Delivery Performance Dashboard")
st.markdown("---")

# Load data
@st.cache_data
def load_data():
    orders = pd.read_csv('../data/olist_orders_dataset.csv')
    reviews = pd.read_csv('../data/olist_order_reviews_dataset.csv')
    customers = pd.read_csv('../data/olist_customers_dataset.csv')
    
    df = orders.merge(reviews, on='order_id', how='left')
    df = df.merge(customers, on='customer_id', how='left')
    
    # Convert dates
    date_cols = [
        'order_purchase_timestamp',
        'order_delivered_customer_date',
        'order_estimated_delivery_date'
    ]
    
    for col in date_cols:
        df[col] = pd.to_datetime(df[col])
    
    # Create delay column
    df['Days_Difference'] = (
        df['order_delivered_customer_date'] - 
        df['order_estimated_delivery_date']
    ).dt.days
    
    # Create status classification
    def classify_delay(x):
        if pd.isna(x):
            return 'Not Delivered'
        elif x <= 0:
            return 'On Time'
        elif x <= 5:
            return 'Late'
        else:
            return 'Super Late'
    
    df['Delivery_Status'] = df['Days_Difference'].apply(classify_delay)
    
    # Filter only delivered orders
    df = df[df['order_status'] == 'delivered']
    
    return df

df = load_data()

# Key metrics
st.subheader("📊 Key Metrics")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Orders", len(df))

with col2:
    on_time_pct = (df['Delivery_Status'] == 'On Time').sum() / len(df) * 100
    st.metric("On Time %", f"{on_time_pct:.1f}%")

with col3:
    late_pct = (df['Delivery_Status'] != 'On Time').sum() / len(df) * 100
    st.metric("Late %", f"{late_pct:.1f}%")

with col4:
    avg_score = df['review_score'].mean()
    st.metric("Avg Review Score", f"{avg_score:.2f}")

st.markdown("---")

# Delivery Status Distribution
st.subheader("📈 Delivery Status Distribution")
status_counts = df['Delivery_Status'].value_counts()
fig1, ax1 = plt.subplots()
ax1.pie(status_counts, labels=status_counts.index, autopct='%1.1f%%', startangle=90)
ax1.axis('equal')
st.pyplot(fig1)

st.markdown("---")

# Late Delivery by State
st.subheader("🌍 Late Delivery % by State")
state_stats = df.groupby('customer_state').agg(
    total_orders=('order_id', 'count'),
    late_orders=('Delivery_Status', lambda x: (x != 'On Time').sum())
)
state_stats['late_percentage'] = (
    state_stats['late_orders'] / state_stats['total_orders']
) * 100
state_stats = state_stats.sort_values(by='late_percentage', ascending=False)

fig2, ax2 = plt.subplots(figsize=(12, 6))
state_stats['late_percentage'].head(15).plot(kind='bar', ax=ax2)
ax2.set_title('Late Delivery % by State (Top 15)')
ax2.set_xlabel('State')
ax2.set_ylabel('Late Percentage (%)')
ax2.tick_params(axis='x', rotation=45)
plt.tight_layout()
st.pyplot(fig2)

st.markdown("---")

# Review Score by Delivery Status
st.subheader("⭐ Review Score by Delivery Status")
score_by_status = df.groupby('Delivery_Status')['review_score'].mean()
fig3, ax3 = plt.subplots(figsize=(10, 6))
score_by_status.plot(kind='bar', ax=ax3)
ax3.set_title('Average Review Score by Delivery Status')
ax3.set_xlabel('Delivery Status')
ax3.set_ylabel('Average Review Score')
ax3.tick_params(axis='x', rotation=45)
plt.tight_layout()
st.pyplot(fig3)

st.markdown("---")

# Delay vs Review Score Scatter
st.subheader("🔗 Delivery Delay vs Review Score")
fig4, ax4 = plt.subplots(figsize=(10, 6))
sns.scatterplot(data=df, x='Days_Difference', y='review_score', alpha=0.5, ax=ax4)
ax4.set_title('Relationship Between Delivery Delay and Review Score')
ax4.set_xlabel('Days Difference (Positive = Late)')
ax4.set_ylabel('Review Score')
ax4.axvline(x=0, color='red', linestyle='--', label='On Time')
ax4.legend()
st.pyplot(fig4)

st.markdown("---")

# Average Delay by State
st.subheader("📊 Average Delivery Delay by State")
avg_delay_by_state = df.groupby('customer_state')['Days_Difference'].mean().sort_values(ascending=False)
fig5, ax5 = plt.subplots(figsize=(12, 6))
avg_delay_by_state.head(15).plot(kind='bar', ax=ax5)
ax5.set_title('Average Delivery Delay by State (Top 15)')
ax5.set_xlabel('State')
ax5.set_ylabel('Average Days Difference')
ax5.tick_params(axis='x', rotation=45)
ax5.axhline(y=0, color='red', linestyle='--', label='On Time')
ax5.legend()
plt.tight_layout()
st.pyplot(fig5)

st.markdown("---")
st.subheader("💡 Key Insights")
st.markdown("""
- **Geographic Impact**: Remote states show higher delivery delays
- **Customer Satisfaction**: Strong correlation between late deliveries and lower review scores
- **Performance Gap**: Significant portion of orders are delivered late, indicating room for improvement
""")
