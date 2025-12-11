SELECT
    customer_id,
    first_name,
    last_name,
    first_name || ' ' || last_name as full_name,
    email
FROM FINANCIAL_DW.PUBLIC.CUSTOMERS