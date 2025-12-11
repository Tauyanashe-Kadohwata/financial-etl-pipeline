Project 1: Financial Ledger System (OLTP)

Project Overview
This project simulates a high-integrity banking backend system capable of managing customers, accounts, and real-time financial transactions. The primary goal was to build an OLTP (Online Transaction Processing) system that enforces strict data consistency, ACID compliance, and efficient data ingestion.

The system ingests synthetic data generated via Python and manages financial operations (Transfers) using database-level Stored Procedures to prevent race conditions and ensure atomicity.

🛠 Tech Stack
Database: PostgreSQL (Local)

Language: Python 3.11

ETL Libraries: pandas, psycopg2, faker

Database Tooling: pgAdmin 4, PL/pgSQL

Architecture & Design Decisions
1. Database Schema (Third Normal Form)
The database was designed in 3NF to minimize data redundancy and maintain referential integrity.

Getty Images
Explore

customers: Stores identity.

accounts: Stores balances and links to customers.

Constraint: CHECK (balance >= 0) ensures no account can go negative.

Constraint: DECIMAL(15,2) used instead of FLOAT to prevent floating-point math errors common in financial software.

transactions: An immutable ledger of all money movement.

2. Stored Procedures & Transactions
Decision: Instead of handling the money transfer logic in Python, I implemented it as a PostgreSQL Stored Procedure (transfer_funds).

Why?

ACID Compliance (Atomicity): If Python crashes halfway through a transfer (after deducting from Sender but before crediting Receiver), money disappears. By using a Stored Procedure with COMMIT and ROLLBACK logic, the database treats the entire operation as a single atomic unit. It either fully succeeds or fully fails.

Performance: A Stored Procedure runs directly on the database server, requiring only one network round-trip instead of sending multiple SQL commands back and forth.

Data Integrity: It locks the rows being modified, preventing race conditions where two users might try to withdraw the same money simultaneously.

3. Python Generators for Data Creation
Decision: I used Python Generators (yield) combined with the Faker library to create the initial dataset.

Why?

Memory Efficiency: Generating data into a list ([]) loads the entire dataset into RAM. Generators produce one item at a time, allowing this script to theoretically scale to millions of rows without crashing the machine due to MemoryError.

4. Sequential Loading Pipeline
Decision: The ingestion script loads data in a specific dependency order (Customers -> Accounts -> Transactions).

Why?

Referential Integrity: The database enforces Foreign Key constraints. Trying to load a Transaction for an Account that doesn't exist yet will result in a hard failure. The pipeline adheres to this strict parent-child hierarchy.

Key Challenges & Solutions
The "Sequence Desync" Bug
Problem: After bulk-loading data with pre-defined IDs (1, 2, 3...) via Python, the Stored Procedure crashed with Duplicate Key Error when trying to create a new transaction.

Root Cause: The database's internal auto-increment counter (SERIAL) was still at 1, unaware of the manually inserted rows.

Solution: Implemented a sequence reset command:

SQL

SELECT setval('transactions_transaction_id_seq', (SELECT MAX(transaction_id) FROM transactions));
Schema vs. Script Mismatch
Problem: The Python script failed with UndefinedColumn errors.

Root Cause: PostgreSQL defaults to lowercase column names, while Python is case-sensitive regarding dictionary keys.

Solution: Audited the schema using information_schema.columns and strictly mapped Python DataFrame columns to the exact PostgreSQL column names.

How to Run This Project
1. Database Setup Execute the DDL scripts in pgAdmin to create the schema:

SQL

CREATE TABLE customers (...);
CREATE TABLE accounts (...);
CREATE TABLE transactions (...);
2. Data Generation Run the generator to create synthetic CSV files:

Bash

python data_gen.py
3. Ingest Data Run the ELT pipeline to load CSVs into Postgres:

Bash

python load_data.py
4. Execute Transfer (Test) Use the Stored Procedure to move money safely:

SQL

[CALL transfer_funds(1, 2, 50.00);]

Verification
To verify the system works, check the Audit Log:

SQL

[SELECT * FROM transactions WHERE transaction_type = 'Transfer' ORDER BY transaction_date DESC LIMIT 1;]