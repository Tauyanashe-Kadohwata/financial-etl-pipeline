CREATE TABLE customers (
   customer_id SERIAL PRIMARY KEY,
   customer_name VARCHAR(100),
   email VARCHAR(100) UNIQUE NOT NULL,
   join_date DATE DEFAULT CURRENT_DATE
);