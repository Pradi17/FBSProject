# Smart Institute Management System (SIMS)
A teaching project with two front ends:
- `main_cui.py`: menu-driven terminal application
- `main_gui.py`: Tkinter desktop application

Both use the same MySQL database and shared service layer.

## 1. Requirements
- Python 3.10+
- MySQL Server 8+
- pip

Install dependency:
```bash
python -m pip install -r requirements.txt
```

## 2. Database setup
1. Start MySQL Server.
2. Open MySQL Workbench or the MySQL command line.
3. Run `database/schema.sql`.
4. Edit `config.py` and enter your MySQL username/password.

Default database: `smart_institute`

## 3. Run the project
From the project root:
```bash
python main_cui.py
```
or:
```bash
python main_gui.py
```

Default demo login:
- Username: `admin`
- Password: `admin123`

Change this password before using the project beyond classroom demonstrations.

## 4. Modules included
- Admin login
- Student management
- Trainer management
- Batch management
- Attendance management
- Fee payment management
- Examination and result management
- Mock interview evaluation
- Reports
- Pickle backup and restore

## 5. Important design
`services.py` contains shared business logic. The CUI and GUI call the same functions.
`database/db.py` contains database connection and safe CRUD helpers.
`cui/` contains terminal menus.
`gui/` contains Tkinter screens.

This is a classroom project starter, not a production-ready institute ERP. Before real deployment add role-based permissions, password reset, audit logs, encrypted backups, stronger input validation, and proper deployment/security review.

## 6. Suggested classroom development order
1. Run schema and test MySQL connection.
2. Study `models.py` and `database/db.py`.
3. Run CUI and practise CRUD.
4. Study shared methods in `services.py`.
5. Run GUI and compare button events with CUI menu choices.
6. Add reports and backup.
7. Ask students to add one extra module independently.

## 7. Common troubleshooting
- `ModuleNotFoundError: No module named 'mysql'`: run `python -m pip install -r requirements.txt`.
- `Access denied`: check username/password in `config.py`.
- `Can't connect`: ensure MySQL service is running and host/port are correct.
- `Unknown database`: run `database/schema.sql`.
- Tkinter missing on Linux: install the OS package `python3-tk`. Windows Python installers normally include Tkinter.

## 8. Database tables
`admins`, `students`, `trainers`, `batches`, `attendance`, `fee_payments`,
`examinations`, `exam_results`, `mock_interviews`.

Dates should be entered as `YYYY-MM-DD`.
