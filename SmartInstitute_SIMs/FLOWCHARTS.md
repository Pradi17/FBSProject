# SIMS Process Flows

## Overall
```text
START
  |
Choose CUI or GUI
  |
Login
  |
Credentials valid?
  | No -> show error -> Login
  | Yes
  v
Dashboard / Main Menu
  |
Choose module
  |
Collect user input
  |
Validate input
  | Invalid -> show error -> collect again
  | Valid
  v
Call shared service
  |
Database operation
  |
Commit or rollback
  |
Show result / refresh screen
  |
Return to menu/dashboard
  |
Logout -> END
```

## CUI flow
```text
main_cui.py
  -> ensure_demo_admin()
  -> username/password input
  -> authenticate()
  -> run_main_menu()
  -> entity_menu()
  -> input fields
  -> services.add_record / list_records / edit_record / remove_record
  -> database.db
  -> MySQL
```

## GUI flow
```text
main_gui.py
  -> Tk root
  -> LoginWindow
  -> Login button command
  -> authenticate()
  -> Dashboard
  -> open CrudWindow
  -> Entry widgets collect fields
  -> Add / Update / Delete button callback
  -> shared services
  -> database.db
  -> MySQL
  -> Treeview refresh
```

## Add record flow
```text
User enters data
  -> service function
  -> clean_data()
  -> validate required fields
  -> validate email / phone / date / numeric fields
  -> insert_record()
  -> verify table and column whitelist
  -> execute parameterized INSERT
  -> commit
  -> return new ID
```
