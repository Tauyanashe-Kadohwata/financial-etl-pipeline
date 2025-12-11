#------------- Load CSV data to Postgres -------------#
import psycopg2
import pandas as pd 
import os

#----- Postgres Connection -----#
conn = psycopg2.connect(
    host="localhost",
    database="financial_ledger",
    user="postgres",
    password="2004babyy",
    port="5432"  
)
with conn:
    with conn.cursor() as cursor:
        
        # --- STEP 1: LOAD CUSTOMERS (The Parent) ---
        print("Loading Customers...")
        df_cust = pd.read_csv('../csv/customers.csv')
        for index, row in df_cust.iterrows():
            cursor.execute(
                "INSERT INTO customers (customer_id, customer_name, email, join_date) VALUES (%s, %s, %s, %s)",
                (row['customer_id'], row['name'], row['email'], row['joindate'])
            )

        # --- STEP 2: LOAD ACCOUNTS (The Child) ---
        print("Loading Accounts...")
        df_acc = pd.read_csv('../csv/accounts.csv')
        for index, row in df_acc.iterrows():
            cursor.execute(
                "INSERT INTO account (account_id, customer_id, account_type, balance, created_at) VALUES (%s, %s, %s, %s, %s)",
                (row['account_id'], row['customer_id'], row['account_type'], row['balance'], row['created_at'])
            )

        # --- STEP 3: LOAD TRANSACTIONS (The Grandchild) ---
        print("Loading Transactions...")
        df_trans = pd.read_csv('../csv/transactions.csv')
        for index, row in df_trans.iterrows():
            cursor.execute(
                "INSERT INTO transactions (transaction_id, account_id, amount, transaction_type, transaction_date) VALUES (%s, %s, %s, %s, %s)",
                (row['transaction_id'], row['account_id'], row['amount'], row['transaction_type'], row['transaction_date'])
            )

print("Data Loaded Successfully.")
conn.close()


