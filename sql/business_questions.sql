-- CommercePulse SQL business questions
-- Database table: transactions
-- line_value is Quantity x Price, called recorded line value.
-- It is not confirmed revenue.

-- Question 1: How does recorded line value vary by month?
-- Includes every transaction row, including cancellation and adjustment rows.
SELECT
    SUBSTR(invoice_date, 1, 7) AS month,
    COUNT(*) AS transaction_lines,
    ROUND(SUM(line_value), 2) AS recorded_line_value
FROM transactions
GROUP BY SUBSTR(invoice_date, 1, 7)
ORDER BY month;


-- Question 2: Which products have the highest net recorded line value?
-- Keeps negative quantities so reversals offset positive rows.
-- Excludes the known postage and adjustment codes used in the provisional
-- merchandise view.
SELECT
    stock_code,
    description,
    COUNT(*) AS transaction_lines,
    SUM(quantity) AS net_quantity,
    ROUND(SUM(line_value), 2) AS net_recorded_line_value
FROM transactions
WHERE UPPER(TRIM(COALESCE(stock_code, ''))) NOT IN (
    'DOT', 'POST', 'ADJUST', 'ADJUST2', 'D',
    'BANK CHARGES', 'M', 'B', 'AMAZONFEE'
)
GROUP BY stock_code, description
ORDER BY net_recorded_line_value DESC
LIMIT 10;


-- Question 3: Which countries have the highest net recorded line value?
-- Uses the same provisional merchandise exclusions as Question 2.
SELECT
    country,
    COUNT(*) AS transaction_lines,
    ROUND(SUM(line_value), 2) AS net_recorded_line_value
FROM transactions
WHERE UPPER(TRIM(COALESCE(stock_code, ''))) NOT IN (
    'DOT', 'POST', 'ADJUST', 'ADJUST2', 'D',
    'BANK CHARGES', 'M', 'B', 'AMAZONFEE'
)
GROUP BY country
ORDER BY net_recorded_line_value DESC
LIMIT 10;


-- Question 4: How many identifiable customers have multiple non-C invoice codes?
-- This is a repeat-code proxy, not a confirmed repeat-purchase count.
WITH customer_invoice_counts AS (
    SELECT
        customer_id,
        COUNT(DISTINCT invoice) AS non_c_invoice_codes
    FROM transactions
    WHERE customer_id IS NOT NULL
      AND invoice NOT LIKE 'C%'
    GROUP BY customer_id
)
SELECT
    COUNT(*) AS identifiable_customers,
    SUM(
        CASE WHEN non_c_invoice_codes > 1 THEN 1 ELSE 0 END
    ) AS customers_with_multiple_non_c_invoice_codes,
    ROUND(
        100.0 * SUM(
            CASE WHEN non_c_invoice_codes > 1 THEN 1 ELSE 0 END
        ) / COUNT(*),
        2
    ) AS percent_with_multiple_non_c_invoice_codes
FROM customer_invoice_counts;


-- Question 5: Which countries have the most C-prefixed invoice lines?
-- The percentage uses all transaction lines in each country as its denominator.
-- It is a C-prefixed line share, not a confirmed cancellation rate.
SELECT
    country,
    COUNT(*) AS total_transaction_lines,
    SUM(CASE WHEN invoice LIKE 'C%' THEN 1 ELSE 0 END)
        AS c_prefixed_invoice_lines,
    ROUND(
        100.0 * SUM(CASE WHEN invoice LIKE 'C%' THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS c_prefixed_line_share_percent
FROM transactions
GROUP BY country
ORDER BY c_prefixed_invoice_lines DESC
LIMIT 10;


-- CommercePulse: Day 7 business questions
-- Table: transactions
-- line_value = quantity * price. It is recorded line value, not confirmed revenue.

-- 1. How does recorded line value vary by month?
-- Includes all transaction rows, including cancellations and adjustments.
SELECT
    SUBSTR(invoice_date, 1, 7) AS month,
    COUNT(*) AS transaction_lines,
    ROUND(SUM(line_value), 2) AS recorded_line_value
FROM transactions
GROUP BY SUBSTR(invoice_date, 1, 7)
ORDER BY month;


-- 2. Which products have the highest net recorded line value?
-- Keeps negative rows so reversals can offset positive rows.
-- Excludes the known postage and adjustment codes used in the EDA.
SELECT
    stock_code,
    description,
    COUNT(*) AS transaction_lines,
    SUM(quantity) AS net_quantity,
    ROUND(SUM(line_value), 2) AS net_recorded_line_value
FROM transactions
WHERE UPPER(TRIM(COALESCE(stock_code, ''))) NOT IN (
    'DOT', 'POST', 'ADJUST', 'ADJUST2', 'D',
    'BANK CHARGES', 'M', 'B', 'AMAZONFEE'
)
GROUP BY stock_code, description
ORDER BY net_recorded_line_value DESC
LIMIT 10;


-- 3. Which countries have the highest net recorded line value?
-- Uses the same known postage and adjustment exclusions as Question 2.
SELECT
    country,
    COUNT(*) AS transaction_lines,
    ROUND(SUM(line_value), 2) AS net_recorded_line_value
FROM transactions
WHERE UPPER(TRIM(COALESCE(stock_code, ''))) NOT IN (
    'DOT', 'POST', 'ADJUST', 'ADJUST2', 'D',
    'BANK CHARGES', 'M', 'B', 'AMAZONFEE'
)
GROUP BY country
ORDER BY net_recorded_line_value DESC
LIMIT 10;


-- 4. How many identifiable customers have multiple non-C invoice codes?
-- This is a repeat-code proxy, not a confirmed repeat-purchase count.
WITH customer_invoice_counts AS (
    SELECT
        customer_id,
        COUNT(DISTINCT invoice) AS non_c_invoice_codes
    FROM transactions
    WHERE customer_id IS NOT NULL
      AND invoice NOT LIKE 'C%'
    GROUP BY customer_id
)
SELECT
    COUNT(*) AS identifiable_customers,
    SUM(
        CASE WHEN non_c_invoice_codes > 1 THEN 1 ELSE 0 END
    ) AS customers_with_multiple_non_c_invoice_codes,
    ROUND(
        100.0 * SUM(
            CASE WHEN non_c_invoice_codes > 1 THEN 1 ELSE 0 END
        ) / COUNT(*),
        2
    ) AS percent_with_multiple_non_c_invoice_codes
FROM customer_invoice_counts;


-- 5. Which countries have the most C-prefixed invoice lines?
-- The share uses all transaction lines in each country as its denominator.
-- It is a C-prefixed line share, not a confirmed cancellation rate.
SELECT
    country,
    COUNT(*) AS total_transaction_lines,
    SUM(CASE WHEN invoice LIKE 'C%' THEN 1 ELSE 0 END)
        AS c_prefixed_invoice_lines,
    ROUND(
        100.0 * SUM(CASE WHEN invoice LIKE 'C%' THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS c_prefixed_line_share_percent
FROM transactions
GROUP BY country
ORDER BY c_prefixed_invoice_lines DESC
LIMIT 10;