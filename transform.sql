-- Report 1: sales per day
DROP TABLE IF EXISTS daily_sales;
CREATE TABLE daily_sales AS
SELECT
    order_date,
    COUNT(*)                    AS total_orders,
    COUNT(DISTINCT customer_id) AS customers,
    SUM(quantity * unit_price)  AS revenue
FROM orders
WHERE status <> 'cancelled'
GROUP BY order_date;

-- Report 2: sales per product
DROP TABLE IF EXISTS product_sales;
CREATE TABLE product_sales AS
SELECT
    product,
    SUM(quantity)              AS units_sold,
    SUM(quantity * unit_price) AS revenue
FROM orders
WHERE status <> 'cancelled'
GROUP BY product;