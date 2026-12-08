# clean_fact_payments.py
# ------------------------------------------------------------
# This script removes orphan rows from FactPayments (payments_clean.csv)
# where the member_id does not exist in DimMembers (members_clean.csv).
# It overwrites the original payments_clean.csv with the cleaned version.
# ------------------------------------------------------------
import pandas as pd
import os

# Paths – adjust if your folder layout changes
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "data", "processed"))
MEMBERS_FILE = os.path.join(BASE_DIR, "members_clean.csv")
PAYMENTS_FILE = os.path.join(BASE_DIR, "payments_clean.csv")

def main():
    # Load cleaned members and payments
    members = pd.read_csv(MEMBERS_FILE, dtype={"member_id": str})
    payments = pd.read_csv(PAYMENTS_FILE, dtype={"member_id": str})

    # Identify valid member IDs
    valid_ids = set(members["member_id"].dropna().unique())

    # Filter payments to keep only rows with a matching member_id
    before = len(payments)
    payments_clean = payments[payments["member_id"].isin(valid_ids)].copy()
    after = len(payments_clean)

    # Report how many rows were removed
    removed = before - after
    print(f"Payments before cleaning: {before}")
    print(f"Payments after cleaning : {after}")
    print(f"Removed orphan rows   : {removed}")

    # Overwrite the original CSV
    payments_clean.to_csv(PAYMENTS_FILE, index=False)
    print("Cleaned payments saved to:", PAYMENTS_FILE)

if __name__ == "__main__":
    main()
