-- models/mart_vip_dashboard.sql

WITH customers AS (
    SELECT * FROM {{ ref('stg_customers') }}
),

accounts AS (
    SELECT * FROM {{ ref('stg_accounts') }}
),

transactions AS (
    SELECT * FROM {{ ref('stg_transactions') }}
),

last_activity AS (
    SELECT 
        account_id, 
        MAX(transaction_date) as last_txn_date
    FROM transactions
    GROUP BY account_id
)

SELECT 
    c.full_name,
    c.email,
    SUM(a.balance) as total_balance,
    COUNT(a.account_id) as num_accounts,
    MAX(l.last_txn_date) as last_transaction
FROM customers c
JOIN accounts a ON c.customer_id = a.customer_id
LEFT JOIN last_activity l ON a.account_id = l.account_id
GROUP BY c.full_name, c.email