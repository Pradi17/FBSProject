# SIMS Test Cases

Run tests after creating the schema and configuring MySQL.

| ID | Module | Test input/action | Expected result |
|---|---|---|---|
| TC-01 | Login | admin / admin123 | Login succeeds on first setup |
| TC-02 | Login | wrong password | Login rejected |
| TC-03 | Student | Add valid student | Record inserted |
| TC-04 | Student | Blank full name | Validation error |
| TC-05 | Student | Invalid email | Validation error |
| TC-06 | Student | Phone with 9 digits | Validation error |
| TC-07 | Student | Duplicate email | MySQL unique constraint error displayed |
| TC-08 | Student | View all | Student rows shown |
| TC-09 | Student | Update existing ID | Record updated |
| TC-10 | Student | Update unknown ID | No matching record message |
| TC-11 | Student | Delete existing ID | Record deleted |
| TC-12 | Attendance | Status = Present | Attendance inserted |
| TC-13 | Attendance | Status = Holiday | Validation error |
| TC-14 | Attendance | Same student/date twice | Unique constraint error |
| TC-15 | Fees | Paid amount > total fee | Validation error |
| TC-16 | Fees | Valid partial payment | Payment inserted |
| TC-17 | Exam | Valid exam | Exam inserted |
| TC-18 | Result | Marks exceed total marks | Add this validation as student extension |
| TC-19 | Backup | Create backup | `.pkl` file created in backups |
| TC-20 | Database | Stop MySQL and add record | Clear database error displayed |
| TC-21 | GUI | Select row in Treeview | Form fields populated |
| TC-22 | GUI | Delete selected row and cancel | Row remains |
| TC-23 | GUI | Delete selected row and confirm | Row deleted |
| TC-24 | CUI | Enter invalid menu choice | Invalid choice message |

## Manual test record
For every test, students should write:
- Test case ID
- Date
- Input
- Expected output
- Actual output
- Pass / Fail
- Tester name
