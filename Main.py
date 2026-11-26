from Functions import (
    TEST_CASES,
    calc_record,
    login_user,
    register_user,
    save_records,
    view_records,
)


def get_num(prompt):
    while True:
        try:
            val = float(input(prompt).strip())
            if val >= 0:
                return val
            print("Must be >= 0.")
        except ValueError:
            print("Invalid number.")


def logged_in_menu(user_id):
    while True:
        print("\n--- Logged-In Menu ---")
        print("1. Calculate Tax | 2. View Records | 3. Run T01-T05 | 4. Logout")
        choice = input("Choice (1-4): ").strip()

        if choice == "1":
            income = get_num("Annual Income: ")
            relief = get_num("Total Tax Relief: ")
            df = save_records([calc_record(user_id, "PERSONAL", income, relief)])
            print("\n--- Result ---\n" + df.to_string(index=False))
        elif choice == "2":
            view_records()
        elif choice == "3":
            recs = [calc_record(user_id, cid, inc, rel) for cid, inc, rel in TEST_CASES]
            df = save_records(recs)
            print("\n--- T01-T05 Results ---\n" + df.to_string(index=False))
        elif choice == "4":
            print("Logged out.")
            break
        else:
            print("Invalid choice.")


def main():
    while True:
        print("\n=== Main Menu ===")
        print("1. Register | 2. Login | 3. Exit")
        choice = input("Choice (1-3): ").strip()

        if choice == "1":
            while True:
                ok, msg = register_user(input("User ID: "), input("12-Digit IC: "))
                print(msg)
                if ok:
                    break
        elif choice == "2":
            if login_user(input("User ID: "), input("Password (last 4 IC digits): ")):
                logged_in_menu(input("Confirm User ID for session: "))
            else:
                print("Invalid login.")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()