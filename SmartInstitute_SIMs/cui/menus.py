"""Menu-driven CUI. All operations call the shared services layer."""
from services import ENTITY_CONFIG, list_records, add_record, edit_record, remove_record, attendance_percentage, fee_summary
from utilities.backup import create_backup, read_backup

def pause():
    input("\nPress Enter to continue...")

def show_records(entity):
    rows = list_records(entity)
    print(f"\n{entity.upper()} ({len(rows)} records)")
    print("-" * 90)
    for row in rows:
        print(" | ".join("" if value is None else str(value) for value in row))
    if not rows:
        print("No records found.")

def entity_menu(entity):
    while True:
        print(f"\n--- {entity.upper()} ---")
        print("1. Add\n2. View all\n3. Update\n4. Delete\n5. Back")
        choice = input("Choice: ").strip()
        cfg = ENTITY_CONFIG[entity]
        try:
            if choice == "1":
                values = [input(label + ": ") for label in cfg["labels"]]
                new_id = add_record(entity, values)
                print(f"Record added successfully. New ID: {new_id}")
            elif choice == "2":
                show_records(entity)
            elif choice == "3":
                show_records(entity)
                record_id = input(f"Enter {cfg['pk']} to update: ")
                values = [input(label + ": ") for label in cfg["labels"]]
                count = edit_record(entity, record_id, values)
                print("Record updated." if count else "No matching record found.")
            elif choice == "4":
                show_records(entity)
                record_id = input(f"Enter {cfg['pk']} to delete: ")
                confirm = input("Confirm delete? (y/n): ").lower()
                if confirm == "y":
                    count = remove_record(entity, record_id)
                    print("Record deleted." if count else "No matching record found.")
            elif choice == "5":
                return
            else:
                print("Please select a valid option.")
        except Exception as exc:
            print(f"Could not complete operation: {exc}")
        pause()

def run_main_menu():
    entities = list(ENTITY_CONFIG)
    while True:
        print("\n" + "=" * 55)
        print("                 ADMIN DASHBOARD")
        print("=" * 55)
        for i, name in enumerate(entities, 1):
            print(f"{i}. {name}")
        print(f"{len(entities)+1}. Reports")
        print(f"{len(entities)+2}. Backup / Restore")
        print(f"{len(entities)+3}. Logout")
        choice = input("Enter choice: ").strip()
        try:
            number = int(choice)
            if 1 <= number <= len(entities):
                entity_menu(entities[number-1])
            elif number == len(entities)+1:
                sid = input("Student ID for attendance/fee summary: ")
                print("Attendance:", attendance_percentage(sid), "%")
                total, paid, due = fee_summary(sid)
                print(f"Fees: total={total:.2f}, paid={paid:.2f}, pending={due:.2f}")
                pause()
            elif number == len(entities)+2:
                print("1. Create backup\n2. Read backup\n3. Back")
                sub = input("Choice: ")
                if sub == "1":
                    print("Backup saved:", create_backup())
                elif sub == "2":
                    print(read_backup())
                pause()
            elif number == len(entities)+3:
                print("Logged out.")
                return
            else:
                print("Invalid choice.")
        except Exception as exc:
            print(f"Error: {exc}")
            pause()
