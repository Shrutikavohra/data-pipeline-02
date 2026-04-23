import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("postgresql://admin:admin@localhost:5432/analytics")

def load():
    users = pd.read_csv("data/users.csv")
    accounts = pd.read_csv("data/accounts.csv")
    payments = pd.read_csv("data/payments.csv")
    events = pd.read_json("data/events.json")

    users.to_sql("raw_users", engine, if_exists="replace", index=False)
    accounts.to_sql("raw_accounts", engine, if_exists="replace", index=False)
    payments.to_sql("raw_payments", engine, if_exists="replace", index=False)
    events.to_sql("raw_events", engine, if_exists="replace", index=False)

    print("✅ Data loaded successfully")

if __name__ == "__main__":
    load()