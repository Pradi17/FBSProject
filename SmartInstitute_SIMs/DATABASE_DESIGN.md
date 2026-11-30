# Database Design and SQL Explanation

Database name: `smart_institute`

Run `database/schema.sql` in MySQL Workbench.

## Tables and columns

### admins
- `admin_id`: primary key.
- `username`: unique login name.
- `password_hash`: stored password hash.
- `created_at`: account creation timestamp.

### trainers
- `trainer_id`: primary key.
- `name`: trainer name.
- `email`: unique email.
- `phone`: contact number.
- `subject`: trainer's subject.

### batches
- `batch_id`: primary key.
- `batch_name`: unique batch name.
- `course`: course name.
- `trainer_id`: foreign key to trainers.
- `start_date`, `end_date`: batch schedule.

### students
- `student_id`: primary key.
- `full_name`, `email`, `phone`, `gender`, `course`.
- `batch_id`: foreign key to batches.
- `admission_date`: admission date.

### attendance
- `attendance_id`: primary key.
- `student_id`: foreign key to students.
- `attendance_date`: date of class.
- `status`: Present, Absent or Late.
- Unique constraint prevents two attendance records for the same student on the same date.

### fee_payments
- `payment_id`: primary key.
- `student_id`: foreign key to students.
- `total_fee`: total course fee copied into this simplified record.
- `paid_amount`: amount paid in this transaction.
- `payment_date`, `payment_mode`, `receipt_no`.

### examinations
- `exam_id`: primary key.
- `exam_name`, `subject`, `exam_date`, `total_marks`.

### exam_results
- `result_id`: primary key.
- `exam_id`: foreign key to examinations.
- `student_id`: foreign key to students.
- `obtained_marks`: marks earned.
- Unique constraint allows one result per student per examination.

### mock_interviews
- `mock_id`: primary key.
- `student_id`: foreign key to students.
- `mock_date`, `technical_marks`, `communication_marks`, `feedback`.

## Relationship summary
- trainers 1 — many batches
- batches 1 — many students
- students 1 — many attendance records
- students 1 — many fee payments
- examinations 1 — many exam results
- students 1 — many exam results
- students 1 — many mock interviews

## SQL practice for students

```sql
USE smart_institute;

-- View all students
SELECT * FROM students;

-- Find one student
SELECT * FROM students WHERE student_id = 1;

-- Search by name
SELECT * FROM students WHERE full_name LIKE '%rahul%';

-- Students with batch names
SELECT s.student_id, s.full_name, s.course, b.batch_name
FROM students AS s
LEFT JOIN batches AS b ON s.batch_id = b.batch_id;

-- Attendance count by status
SELECT student_id, status, COUNT(*) AS total
FROM attendance
GROUP BY student_id, status;

-- Total payments received per student
SELECT student_id, SUM(paid_amount) AS total_paid
FROM fee_payments
GROUP BY student_id;

-- Exam result with student and exam names
SELECT s.full_name, e.exam_name, r.obtained_marks, e.total_marks
FROM exam_results AS r
JOIN students AS s ON r.student_id = s.student_id
JOIN examinations AS e ON r.exam_id = e.exam_id;
```

## Why parameterized queries?
Use:
```python
cursor.execute(
    "SELECT * FROM students WHERE student_id = %s",
    (student_id,)
)
```
Do not build SQL by concatenating user input. Parameterized values help prevent SQL injection.
