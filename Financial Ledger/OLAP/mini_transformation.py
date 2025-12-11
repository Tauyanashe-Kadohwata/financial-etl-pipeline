import pandas as pd

df = pd.read_csv("new_transactions.csv")

df['transaction_type'] = df['transaction_type'].replace('Deopsit', 'Deposit')
print(df['transaction_type'])
df.to_csv("new_transactions.csv", index=False)
