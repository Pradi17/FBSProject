"""Entry point for the command-line version."""
from auth import ensure_demo_admin, authenticate
from cui.menus import run_main_menu

def main():
    try:
        ensure_demo_admin()
        print("=" * 55)
        print("       SMART INSTITUTE MANAGEMENT SYSTEM")
        print("=" * 55)
        for attempt in range(3):
            username = input("Username: ").strip()
            password = input("Password: ")
            if authenticate(username, password):
                print("\nLogin successful. Welcome!")
                run_main_menu()
                return
            print("Invalid credentials. Try again.\n")
        print("Too many failed attempts. Application closed.")
    except Exception as exc:
        print(f"Application error: {exc}")
        print("Check MySQL service, config.py and database/schema.sql.")

if __name__ == "__main__":
    main()
