import psycopg2
import pandas as pd
import os

conn = psycopg2.connect(
    host="localhost",
    database="financial_ledger",
    user="postgres",
    password="mypassword",
    port="5432" 
)

def extracted_table(account, new_accounts):
    query = f"SELECT * FROM {account}"
    df = pd.read_sql_query(query, conn)
    df.to_csv(new_accounts, index=False)

extracted_table("customers", "new_customers.csv")
extracted_table("account", "new_accounts.csv")
extracted_table("transactions", "new_transactions.csv")

conn.close()