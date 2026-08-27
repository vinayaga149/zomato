import streamlit as st
import pandas as pd
from database import get_connection

st.set_page_config(
    page_title="Zomato Data Analysis",
    page_icon="🍔",
    layout="wide"
)

st.title("🍔 Zomato Data Analysis Dashboard")
st.write("MySQL + Python + Streamlit")

# Connect to MySQL
try:
    conn = get_connection()
    st.success("MySQL connected successfully!")
except Exception as e:
    st.error(f"MySQL connection failed: {e}")
    st.stop()

# =========================
# BUSINESS SUMMARY
# =========================

summary_query = """
SELECT
    COUNT(*) AS total_orders,
    ROUND(SUM(FoodCost), 2) AS food_revenue,
    ROUND(SUM(DeliveryFee), 2) AS delivery_revenue,
    ROUND(SUM(FoodCost + DeliveryFee - Discount), 2) AS total_revenue,
    ROUND(AVG(DeliveryTimeMinutes), 2) AS avg_delivery_time
FROM orders;
"""

summary = pd.read_sql(summary_query, conn).iloc[0]

st.subheader("📊 Business Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Orders",
    f"{int(summary['total_orders']):,}"
)

col2.metric(
    "Food Revenue",
    f"₹{summary['food_revenue']:,.2f}"
)

col3.metric(
    "Total Revenue",
    f"₹{summary['total_revenue']:,.2f}"
)

col4.metric(
    "Avg Delivery Time",
    f"{summary['avg_delivery_time']:.2f} min"
)

st.divider()

# =========================
# TOP RESTAURANTS
# =========================

st.subheader("🏆 Top 10 Restaurants by Orders")

restaurant_query = """
SELECT
    r.RestaurantName,
    COUNT(o.OrderID) AS total_orders,
    ROUND(
        SUM(o.FoodCost + o.DeliveryFee - o.Discount), 2
    ) AS total_revenue
FROM orders o
JOIN restaurants r
    ON o.RestaurantID = r.RestaurantID
GROUP BY r.RestaurantID, r.RestaurantName
ORDER BY total_orders DESC
LIMIT 10;
"""

restaurants = pd.read_sql(restaurant_query, conn)

st.dataframe(
    restaurants,
    use_container_width=True,
    hide_index=True
)

st.subheader("📈 Orders by Restaurant")

st.bar_chart(
    restaurants.set_index("RestaurantName")["total_orders"]
)

st.divider()

# =========================
# DELIVERY PERFORMANCE
# =========================

st.subheader("🚚 Delivery Performance")

delivery_query = """
SELECT
    ROUND(AVG(DeliveryTimeMinutes), 2) AS average_delivery,
    MIN(DeliveryTimeMinutes) AS fastest_delivery,
    MAX(DeliveryTimeMinutes) AS slowest_delivery
FROM orders;
"""

delivery = pd.read_sql(delivery_query, conn).iloc[0]

d1, d2, d3 = st.columns(3)

d1.metric(
    "Average",
    f"{delivery['average_delivery']:.2f} min"
)

d2.metric(
    "Fastest",
    f"{delivery['fastest_delivery']:.0f} min"
)

d3.metric(
    "Slowest",
    f"{delivery['slowest_delivery']:.0f} min"
)

st.divider()

# =========================
# CUSTOMER SENTIMENT
# =========================

st.subheader("😊 Customer Sentiment")

sentiment_query = """
SELECT
    Sentiment,
    COUNT(*) AS total_reviews
FROM `customer_feedback (1)`
GROUP BY Sentiment
ORDER BY total_reviews DESC;
"""

sentiment = pd.read_sql(sentiment_query, conn)

st.dataframe(
    sentiment,
    use_container_width=True,
    hide_index=True
)

st.bar_chart(
    sentiment.set_index("Sentiment")["total_reviews"]
)

conn.close()