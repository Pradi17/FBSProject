# Teacher's Detailed Teaching Guide

## Project objective
Students will build one institute-management application with two interfaces:
- CUI: terminal menus and keyboard input
- GUI: Tkinter forms, buttons, tables and message boxes

Both call the same service functions and use the same MySQL database.

## Explain the architecture
1. Presentation layer: `cui/` and `gui/`.
2. Business logic layer: `services.py`.
3. Data-access layer: `database/db.py`.
4. Database: MySQL tables created by `database/schema.sql`.
5. Utilities: validation, decorators and pickle backup.

Explain why this separation matters: changing the interface should not require rewriting the business rules.

## Suggested live teaching sequence
### Class 1: Problem understanding
Discuss institute entities and relationships. Draw:
Admin -> Students / Trainers / Batches -> Attendance / Fees / Exams / Mock interviews.

### Class 2: Database
Teach primary key, foreign key, UNIQUE, NOT NULL, ON DELETE CASCADE and ON DELETE SET NULL.
Run schema.sql and inspect tables.

### Class 3: Connection
Teach `mysql.connector.connect`, cursor, `execute`, `fetchone`, `fetchall`, `commit`, `rollback`, and `close`.
Demonstrate `test_connection()`.

### Class 4: CUI
Teach while loop, menu, input, if/elif, functions, exceptions.
Run `main_cui.py`, then create and view student records.

### Class 5: CRUD and parameterized SQL
Explain INSERT, SELECT, UPDATE, DELETE.
Explain why values use `%s` placeholders rather than string concatenation.

### Class 6: OOP
Teach `Student`, `Person`, `Trainer`, inheritance and `super()`.
Ask students to add a `Course` class.

### Class 7: Advanced Python
Explain decorators using `@log_action`, regex validation, date validation, and pickle backup.
Explain that pickle files must only be loaded when trusted.

### Class 8: Tkinter
Teach root window, Label, Entry, Button, Frame, Toplevel, Treeview, Scrollbar, grid/pack, command callbacks and messagebox.
Run `main_gui.py`.

### Class 9: Reuse
Trace a GUI Add button:
Button -> add() -> services.add_record() -> clean_data() -> database.insert_record() -> MySQL.
Trace the equivalent CUI flow and compare them.

### Class 10: Testing and presentation
Test valid and invalid email, invalid phone, duplicate email, invalid foreign key, missing values, update, delete, and database-offline scenarios.

## Important teaching notes / limitations
- The demo login is seeded automatically as `admin / admin123`. Change it for any real deployment.
- This classroom starter uses SHA-256 hashing for demonstration; production authentication should use a password-hashing algorithm such as Argon2 or bcrypt with per-password salts.
- The GUI uses a generic CRUD window to keep the teaching code understandable. It does not yet use dropdowns for foreign keys; students enter related record IDs.
- The reports window is represented by summary calculations. Students can extend it with CSV export and richer reports.
- The backup currently exports selected master data tables. Extend it to include all tables and implement a controlled restore process as an advanced assignment.
- `attendance_percentage` counts `Present` and `Late` as attended. Discuss and agree on the institute's policy.
- `fee_summary` assumes each payment row repeats the total course fee. For a production design, use a separate fee-invoice table and payment transactions.
- Use parameterized SQL for values. Table and column identifiers are restricted through a whitelist in `database/db.py`.
