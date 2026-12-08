# clean_all_fact_data.py
# ------------------------------------------------------------
# This script removes orphan rows from all Fact tables where the 
# member_id does not exist in the DimMembers table.
# ------------------------------------------------------------
import pandas as pd
import os

# Paths
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "data", "processed"))
MEMBERS_FILE = os.path.join(BASE_DIR, "members_clean.csv")

# List of fact files to clean
FACT_FILES = [
    "payments_clean.csv",
    "visits_clean.csv",
    "bookings_clean.csv"
]

def clean_file(file_name, valid_ids):
    file_path = os.path.join(BASE_DIR, file_name)
    if not os.path.exists(file_path):
        print(f"Skipping {file_name} - file not found.")
        return

    df = pd.read_csv(file_path, dtype={"member_id": str})
    
    before = len(df)
    # Also drop rows where member_id itself is NaN/Blank
    df = df.dropna(subset=["member_id"])
    
    # Keep only rows with a matching member_id in the dimension
    df_clean = df[df["member_id"].isin(valid_ids)].copy()
    after = len(df_clean)
    
    removed = before - after
    print(f"File: {file_name}")
    print(f"  Rows before: {before}")
    print(f"  Rows after : {after}")
    print(f"  Removed    : {removed}")
    
    df_clean.to_csv(file_path, index=False)

def main():
    if not os.path.exists(MEMBERS_FILE):
        print(f"Error: {MEMBERS_FILE} not found.")
        return

    members = pd.read_csv(MEMBERS_FILE, dtype={"member_id": str})
    valid_ids = set(members["member_id"].dropna().unique())
    print(f"Found {len(valid_ids)} valid member IDs in DimMembers.\n")

    for fact_file in FACT_FILES:
        clean_file(fact_file, valid_ids)

if __name__ == "__main__":
    main()
