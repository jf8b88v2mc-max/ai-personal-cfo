from src.load_data import load_transactions
from src.clean_data import clean_transactions
from src.categorise import categorise_transactions
from src.analysis import calculate_summary, category_summary


df = load_transactions("data/raw/sample_transactions.csv")
df = clean_transactions(df)
df = categorise_transactions(df)

summary = calculate_summary(df)
categories = category_summary(df)

print("Transactions:")
print(df)

print("\nSummary:")
print(summary)

print("\nExpenses by category:")
print(categories)