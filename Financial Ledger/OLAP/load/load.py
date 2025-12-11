import snowflake.connector
import os

# --- 1. CONNECT TO SNOWFLAKE ---
print("Connecting to Snowflake...")
conn = snowflake.connector.connect(
    user="TAUYANASHEKADOHWATA04",
    password="B5rSDYhm5L6i45Y",
    account="HBMSOFO-VO37453",
    warehouse="COMPUTE_WH",
    database="FINANCIAL_DW",
    schema="PUBLIC"
)
cur = conn.cursor()
print("Connected!")

# --- 2. CONFIGURATION ---
# The folder on your laptop where the CSVs are
base_folder = r"C:\Users\CEM\Documents\project-prep-tasks\Financial Ledger\OLAP\extracted_data"

files_to_load = [
    ('new_customers.csv', 'CUSTOMERS'),
    ('new_accounts.csv', 'ACCOUNTS'),
    ('new_transactions.csv', 'TRANSACTIONS')
]

for filename, tablename in files_to_load:
    print(f"--- Processing {tablename} ---")

    full_path = os.path.join(base_folder, filename)
    
    file_path_sql = full_path.replace('\\', '/')
    
    print(f"Uploading {filename}...")
    put_query = f"PUT 'file://{file_path_sql}' @%{tablename}"
    cur.execute(put_query)
    
    print(f"Copying into {tablename} table...")
    copy_query = f"""
    COPY INTO {tablename}
    FROM @%{tablename}
    FILE_FORMAT = (TYPE = CSV, FIELD_OPTIONALLY_ENCLOSED_BY = '"', SKIP_HEADER = 1)
    ON_ERROR = 'CONTINUE'
    """
    cur.execute(copy_query)
    print("Success.")

print("--- Final Count ---")
cur.execute("SELECT COUNT(*) FROM TRANSACTIONS")
count = cur.fetchone()[0]
print(f"Total Transactions loaded: {count}")

conn.close()