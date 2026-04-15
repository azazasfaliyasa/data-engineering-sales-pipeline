-- Check total rows
SELECT COUNT(*) FROM sales;

-- Check null values
SELECT *
FROM sales
WHERE sales IS NULL OR profit IS NULL;

-- Check duplicate order_id
SELECT order_id, COUNT(*)
FROM sales
GROUP BY order_id
HAVING COUNT(*) > 1;