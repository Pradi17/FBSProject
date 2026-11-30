# SIMS — Complete Project Documentation

## 1. Project overview
**Project title:** Smart Institute Management System (SIMS)

**Problem statement:** Training institutes maintain student, trainer, batch, attendance, fee, exam and mock-interview records. Maintaining these records manually can lead to duplicate data, calculation mistakes and slow reporting. SIMS centralizes these activities in one desktop application.

**Objective:** Build one Python application with two user interfaces:
1. CUI (Command User Interface): menu-driven terminal program.
2. GUI (Graphical User Interface): Tkinter desktop program.

Both interfaces call the same service functions and use the same MySQL database. This is deliberate: business rules should not be duplicated in two interfaces.

## 2. Scope and actors
### Admin
- Logs into the application.
- Manages students, trainers and batches.
- Records attendance and fee payments.
- Creates examinations and enters results.
- Records mock-interview evaluations.
- Views summaries and creates a backup.

### Student / Trainer
This classroom version stores their records but does not provide separate student or trainer logins. Adding role-based login is an extension assignment.

## 3. Functional requirements
| ID | Requirement | Expected result |
|---|---|---|
| FR-01 | Admin login | Only valid demo admin credentials open the menu/dashboard |
| FR-02 | Add record | New record is inserted and its ID is displayed |
| FR-03 | View records | Records from selected table are displayed |
| FR-04 | Update record | Selected record is updated by primary key |
| FR-05 | Delete record | Confirmation is requested before deletion in GUI |
| FR-06 | Validate email | Invalid email is rejected |
| FR-07 | Validate phone | Phone must contain 10 digits |
| FR-08 | Attendance | Present/Absent/Late entry is stored per student per date |
| FR-09 | Fee payment | Paid amount cannot exceed total fee in one entry |
| FR-10 | Exam result | Marks and student/exam relationship are stored |
| FR-11 | Summary | Attendance percentage and fee balance are calculated |
| FR-12 | Backup | Selected master data is serialized to a trusted local pickle file |

## 4. Non-functional requirements
- Readable modular code.
- Reusable business logic.
- Parameterized SQL values.
- Database transaction commit/rollback.
- Clear error messages.
- Basic input validation.
- Separate CUI and GUI entry points.

## 5. Application architecture
### Presentation layer
- `cui/menus.py`: prints menus, accepts terminal input and calls services.
- `gui/dashboard.py`: creates Tkinter windows and calls services.

### Business logic layer
- `services.py`: validates input, prepares data and coordinates operations.

### Data access layer
- `database/db.py`: opens MySQL connections and performs CRUD operations.

### Utility layer
- `utilities/validation.py`: email, phone, date and required-field validation.
- `utilities/decorators.py`: logging decorator.
- `utilities/backup.py`: pickle backup and read-back example.

### Authentication
- `auth.py`: creates a demo admin if missing and verifies the entered password hash.

## 6. Important execution flow: Add Student
1. User chooses Students → Add.
2. CUI gathers values using `input()` OR GUI gathers values from `Entry` widgets.
3. Both call `services.add_record("Students", values)`.
4. `clean_data()` checks required values, email, phone and date.
5. `insert_record()` checks table/column names against a whitelist.
6. SQL uses `%s` placeholders for values.
7. MySQL executes the INSERT.
8. Transaction is committed.
9. New primary key is returned to the interface.
10. CUI prints the result OR GUI displays a message box and refreshes the Treeview.

## 7. Important Python concepts demonstrated
| Python concept | File / example | What students should explain |
|---|---|---|
| Variables and data types | `services.py` | Values, strings, numbers and None |
| Conditions | `cui/menus.py` | Menu selection and validation |
| Loops | `cui/menus.py` | Repeating menus until logout |
| Functions | `services.py` | Reusable operations |
| Lists and dictionaries | `services.py` | Field lists and record mappings |
| OOP / classes | `models.py`, GUI classes | Objects and methods |
| Inheritance | `models.py` | Trainer inherits Person |
| Decorators | `utilities/decorators.py` | Wrap a function with logging |
| Modules / packages | Whole project | Import and code organization |
| Exception handling | CUI / GUI | Handle invalid input and DB errors |
| Regex | `utilities/validation.py` | Validate email and phone |
| File handling | `utilities/backup.py` | Open files using context manager |
| Pickling | `utilities/backup.py` | Serialize trusted Python data |
| Tkinter | `gui/dashboard.py` | Widgets and event callbacks |
| Database | `database/db.py` | CRUD and transactions |

**Teaching honesty:** The syllabus topics are not all deeply implemented in this starter. For example, generator, reduce, operator overloading, abstract classes, and multithreading are suitable extension exercises rather than essential application logic. Ask students to implement them in a separate practice branch/module instead of forcing irrelevant usage into production code.

## 8. Database relationship guide
- One trainer can be assigned to many batches.
- One batch can contain many students.
- One student can have many attendance entries.
- One student can have many fee payment entries.
- One examination can have many student results.
- One student can have many examination results.
- One student can have many mock-interview evaluations.

## 9. Validation rules
- Full name, course and other mandatory fields cannot be blank.
- Email must match a basic email pattern.
- Phone must be exactly 10 digits.
- Dates use ISO format `YYYY-MM-DD`.
- Attendance status is Present, Absent or Late.
- Paid amount cannot be more than the total fee in a single payment entry.
- Foreign-key IDs must already exist in their parent table.

## 10. Limitations to explain during viva
- Demo authentication is deliberately simple and has one admin account.
- SHA-256 here is for demonstrating hashing, not a recommended password storage system. Real systems should use Argon2id or bcrypt with salts and appropriate parameters.
- The generic GUI uses text fields for related IDs. A polished version should use searchable dropdowns.
- Fee design is simplified. A real system should separate fee invoices from individual payment transactions.
- Pickle must never load files from untrusted sources.
- The backup covers selected master tables only; it is not a complete disaster-recovery system.
- No automatic PDF receipt, email notification, multi-user authorization or audit log is included.
- The application is a learning project and requires security review before real deployment.

## 11. Future enhancements
1. Separate Admin, Trainer and Student roles.
2. Password reset and secure password hashing.
3. Search, pagination and sorting.
4. Course management.
5. Batch dropdowns populated from MySQL.
6. CSV and PDF reports.
7. Fee invoice and installment management.
8. Student performance charts.
9. Audit log and activity history.
10. Full database backup and verified restore.
