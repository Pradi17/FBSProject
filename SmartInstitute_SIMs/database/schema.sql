CREATE DATABASE IF NOT EXISTS smart_institute
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE smart_institute;

CREATE TABLE IF NOT EXISTS admins (
  admin_id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(50) NOT NULL UNIQUE,
  password_hash CHAR(64) NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS trainers (
  trainer_id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(120) UNIQUE,
  phone VARCHAR(20),
  subject VARCHAR(80) NOT NULL
);

CREATE TABLE IF NOT EXISTS batches (
  batch_id INT AUTO_INCREMENT PRIMARY KEY,
  batch_name VARCHAR(80) NOT NULL UNIQUE,
  course VARCHAR(80) NOT NULL,
  trainer_id INT NULL,
  start_date DATE,
  end_date DATE,
  FOREIGN KEY (trainer_id) REFERENCES trainers(trainer_id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS students (
  student_id INT AUTO_INCREMENT PRIMARY KEY,
  full_name VARCHAR(100) NOT NULL,
  email VARCHAR(120) UNIQUE,
  phone VARCHAR(20),
  gender VARCHAR(20),
  course VARCHAR(80) NOT NULL,
  batch_id INT NULL,
  admission_date DATE,
  FOREIGN KEY (batch_id) REFERENCES batches(batch_id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS attendance (
  attendance_id INT AUTO_INCREMENT PRIMARY KEY,
  student_id INT NOT NULL,
  attendance_date DATE NOT NULL,
  status ENUM('Present','Absent','Late') NOT NULL,
  remarks VARCHAR(255),
  UNIQUE KEY uq_attendance (student_id, attendance_date),
  FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS fee_payments (
  payment_id INT AUTO_INCREMENT PRIMARY KEY,
  student_id INT NOT NULL,
  total_fee DECIMAL(10,2) NOT NULL,
  paid_amount DECIMAL(10,2) NOT NULL,
  payment_date DATE NOT NULL,
  payment_mode VARCHAR(30),
  receipt_no VARCHAR(40) UNIQUE,
  FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS examinations (
  exam_id INT AUTO_INCREMENT PRIMARY KEY,
  exam_name VARCHAR(100) NOT NULL,
  subject VARCHAR(80) NOT NULL,
  exam_date DATE NOT NULL,
  total_marks DECIMAL(7,2) NOT NULL
);

CREATE TABLE IF NOT EXISTS exam_results (
  result_id INT AUTO_INCREMENT PRIMARY KEY,
  exam_id INT NOT NULL,
  student_id INT NOT NULL,
  obtained_marks DECIMAL(7,2) NOT NULL,
  UNIQUE KEY uq_exam_student (exam_id, student_id),
  FOREIGN KEY (exam_id) REFERENCES examinations(exam_id) ON DELETE CASCADE,
  FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS mock_interviews (
  mock_id INT AUTO_INCREMENT PRIMARY KEY,
  student_id INT NOT NULL,
  mock_date DATE NOT NULL,
  technical_marks DECIMAL(5,2) NOT NULL,
  communication_marks DECIMAL(5,2) NOT NULL,
  feedback TEXT,
  FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
);
