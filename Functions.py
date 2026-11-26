import os
import pandas as pd

USERS_FILE = "users.csv"
RECORDS_FILE = "tax_records.csv"

TEST_CASES = [
    ("T01", 25000, 9000),
    ("T02", 45000, 12000),
    ("T03", 85000, 15000),
    ("T04", 150000, 20000),
    ("T05", 12000, 15000),
]


def register_user(user_id, ic):
    user_id, ic = user_id.strip(), ic.strip()
    if not user_id or not (ic.isdigit() and len(ic) == 12):
        return False, "Error: User ID cannot be empty and IC must be 12 digits."

    password = ic[-4:]
    cols = ["user_id", "ic", "password"]
    users_df = pd.read_csv(USERS_FILE, dtype=str) if os.path.exists(USERS_FILE) else pd.DataFrame(columns=cols)

    if not users_df.empty and (users_df["user_id"] == user_id).any():
        return False, "Error: User ID already exists."

    new_row = pd.DataFrame([{"user_id": user_id, "ic": ic, "password": password}])
    pd.concat([users_df, new_row], ignore_index=True).to_csv(USERS_FILE, index=False)
    return True, f"Registered! Your password is the last 4 IC digits ({password}). Please log in."


def login_user(user_id, password):
    if not os.path.exists(USERS_FILE):
        return False
    users_df = pd.read_csv(USERS_FILE, dtype=str)
    return not users_df[
        (users_df["user_id"] == user_id.strip()) & (users_df["password"] == password.strip())
    ].empty


def calc_progressive_tax(ci):
    if ci <= 0:
        return 0.0
    if ci <= 5000:
        return 0.0
    if ci <= 20000:
        return (ci - 5000) * 0.01
    if ci <= 35000:
        return 150 + (ci - 20000) * 0.03
    if ci <= 50000:
        return 600 + (ci - 35000) * 0.06
    if ci <= 70000:
        return 1500 + (ci - 50000) * 0.11
    if ci <= 100000:
        return 3700 + (ci - 70000) * 0.19
    if ci <= 400000:
        return 9400 + (ci - 100000) * 0.25
    if ci <= 600000:
        return 84400 + (ci - 400000) * 0.26
    if ci <= 2000000:
        return 136400 + (ci - 600000) * 0.28
    return 528400 + (ci - 2000000) * 0.30


def calc_record(user_id, case_id, income, relief):
    ci = max(0.0, income - relief)
    before_rebate = calc_progressive_tax(ci)
    rebate = 400.0 if ci <= 35000 else 0.0
    final_tax = max(0.0, round(before_rebate - rebate, 2))
    return {
        "user_id": user_id,
        "case_id": case_id,
        "income": round(income, 2),
        "relief": round(relief, 2),
        "chargeable_income": round(ci, 2),
        "tax_before_rebate": round(before_rebate, 2),
        "rebate": rebate,
        "final_tax": final_tax,
    }


def save_records(records):
    # Lists -> dictionary -> list of dicts -> DataFrame -> CSV
    data_dict = {k: [r[k] for r in records] for k in records[0]}
    rows = [{k: data_dict[k][i] for k in data_dict} for i in range(len(records))]
    new_df = pd.DataFrame(rows)

    if os.path.exists(RECORDS_FILE):
        old_df = pd.read_csv(RECORDS_FILE)
        final_df = pd.concat([old_df, new_df], ignore_index=True)
    else:
        final_df = new_df

    final_df.to_csv(RECORDS_FILE, index=False)
    return new_df


def view_records():
    if not os.path.exists(RECORDS_FILE):
        print("\nNo tax records found yet.")
        return
    print("\n=== Tax Records ===")
    print(pd.read_csv(RECORDS_FILE).to_string(index=False))