CREATE TABLE transactions (
   transaction_id SERIAL PRIMARY KEY,
   account_id INT REFERENCES account(account_id) ON DELETE RESTRICT,
   transaction_type VARCHAR(100),
   amount DECIMAL(15, 2) NOT NULL DEFAULT 0.00,
   transaction_date DATE DEFAULT CURRENT_DATE,
   CONSTRAINT chk_positive_balance CHECK (amount >= 0)
);