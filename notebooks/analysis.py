from database import get_connection

conn = get_connection()
cursor = conn.cursor(dictionary=True)

# 1. Overall order and revenue analysis
query1 = """
SELECT
    COUNT(*) AS total_orders,
    ROUND(SUM(FoodCost), 2) AS total_food_revenue,
    ROUND(SUM(DeliveryFee), 2) AS total_delivery_revenue,
    ROUND(SUM(FoodCost + DeliveryFee - Discount), 2) AS total_revenue
FROM orders;
"""

cursor.execute(query1)
result = cursor.fetchone()

print("\n===== ZOMATO BUSINESS SUMMARY =====")
print("Total Orders       :", result["total_orders"])
print("Food Revenue       :", result["total_food_revenue"])
print("Delivery Revenue   :", result["total_delivery_revenue"])
print("Total Revenue      :", result["total_revenue"])


# 2. Average delivery time
query2 = """
SELECT
    ROUND(AVG(DeliveryTimeMinutes), 2) AS avg_delivery_time,
    MIN(DeliveryTimeMinutes) AS fastest_delivery,
    MAX(DeliveryTimeMinutes) AS slowest_delivery
FROM orders;
"""

cursor.execute(query2)
result = cursor.fetchone()

print("\n===== DELIVERY PERFORMANCE =====")
print("Average Delivery   :", result["avg_delivery_time"], "minutes")
print("Fastest Delivery   :", result["fastest_delivery"], "minutes")
print("Slowest Delivery   :", result["slowest_delivery"], "minutes")


# 3. Top restaurants by orders
query3 = """
SELECT
    r.RestaurantID,
    r.RestaurantName,
    COUNT(o.OrderID) AS total_orders
FROM orders o
JOIN restaurants r
    ON o.RestaurantID = r.RestaurantID
GROUP BY r.RestaurantID, r.RestaurantName
ORDER BY total_orders DESC
LIMIT 10;
"""

cursor.execute(query3)
results = cursor.fetchall()

print("\n===== TOP RESTAURANTS BY ORDERS =====")

for row in results:
    print(
        row["RestaurantName"],
        "->",
        row["total_orders"],
        "orders"
    )


cursor.close()
conn.close()