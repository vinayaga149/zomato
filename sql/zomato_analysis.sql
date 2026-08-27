-- ZOMATO DATA ANALYSIS
-- Basic database analysis queries

-- 1. Total number of orders
SELECT COUNT(*) AS total_orders
FROM orders;

-- 2. Total customers
SELECT COUNT(*) AS total_customers
FROM customers;

-- 3. Total restaurants
SELECT COUNT(*) AS total_restaurants
FROM restaurants;

-- 4. Total revenue
SELECT SUM(amount) AS total_revenue
FROM payments;

-- 5. Average order value
SELECT AVG(amount) AS average_order_value
FROM payments;