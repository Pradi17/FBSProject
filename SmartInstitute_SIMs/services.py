"""Shared business logic called by both CUI and GUI."""
from database.db import fetch_all, insert_record, update_record, delete_record
from utilities.validation import required, valid_email, valid_phone, valid_date
from utilities.decorators import log_action

ENTITY_CONFIG = {
    "Students": {
        "table": "students", "pk": "student_id",
        "columns": ["student_id","full_name","email","phone","gender","course","batch_id","admission_date"],
        "fields": ["full_name","email","phone","gender","course","batch_id","admission_date"],
        "labels": ["Full name","Email","Phone","Gender","Course","Batch ID (optional)","Admission date YYYY-MM-DD"],
    },
    "Trainers": {
        "table": "trainers", "pk": "trainer_id",
        "columns": ["trainer_id","name","email","phone","subject"],
        "fields": ["name","email","phone","subject"],
        "labels": ["Name","Email","Phone","Subject"],
    },
    "Batches": {
        "table": "batches", "pk": "batch_id",
        "columns": ["batch_id","batch_name","course","trainer_id","start_date","end_date"],
        "fields": ["batch_name","course","trainer_id","start_date","end_date"],
        "labels": ["Batch name","Course","Trainer ID (optional)","Start date YYYY-MM-DD","End date YYYY-MM-DD"],
    },
    "Attendance": {
        "table": "attendance", "pk": "attendance_id",
        "columns": ["attendance_id","student_id","attendance_date","status","remarks"],
        "fields": ["student_id","attendance_date","status","remarks"],
        "labels": ["Student ID","Date YYYY-MM-DD","Status Present/Absent/Late","Remarks"],
    },
    "Fee Payments": {
        "table": "fee_payments", "pk": "payment_id",
        "columns": ["payment_id","student_id","total_fee","paid_amount","payment_date","payment_mode","receipt_no"],
        "fields": ["student_id","total_fee","paid_amount","payment_date","payment_mode","receipt_no"],
        "labels": ["Student ID","Total fee","Paid amount","Payment date YYYY-MM-DD","Payment mode","Receipt number"],
    },
    "Examinations": {
        "table": "examinations", "pk": "exam_id",
        "columns": ["exam_id","exam_name","subject","exam_date","total_marks"],
        "fields": ["exam_name","subject","exam_date","total_marks"],
        "labels": ["Exam name","Subject","Exam date YYYY-MM-DD","Total marks"],
    },
    "Exam Results": {
        "table": "exam_results", "pk": "result_id",
        "columns": ["result_id","exam_id","student_id","obtained_marks"],
        "fields": ["exam_id","student_id","obtained_marks"],
        "labels": ["Exam ID","Student ID","Obtained marks"],
    },
    "Mock Interviews": {
        "table": "mock_interviews", "pk": "mock_id",
        "columns": ["mock_id","student_id","mock_date","technical_marks","communication_marks","feedback"],
        "fields": ["student_id","mock_date","technical_marks","communication_marks","feedback"],
        "labels": ["Student ID","Mock date YYYY-MM-DD","Technical marks","Communication marks","Feedback"],
    },
}

def clean_data(entity, values):
    cfg = ENTITY_CONFIG[entity]
    data = {}
    for field, value in zip(cfg["fields"], values):
        value = str(value).strip()
        if value == "" and field in ("batch_id","trainer_id","start_date","end_date","gender","remarks","payment_mode","receipt_no","feedback"):
            data[field] = None
        else:
            data[field] = required(value, field.replace("_"," ").title())

    if "email" in data and data["email"] and not valid_email(data["email"]):
        raise ValueError("Please enter a valid email address")
    if "phone" in data and data["phone"] and not valid_phone(data["phone"]):
        raise ValueError("Phone must contain exactly 10 digits")
    for key in ("admission_date","start_date","end_date","attendance_date","payment_date","exam_date","mock_date"):
        if key in data and data[key] and not valid_date(data[key]):
            raise ValueError(f"{key} must be YYYY-MM-DD")
    for key in ("batch_id","trainer_id","student_id","exam_id","total_fee","paid_amount","total_marks","obtained_marks","technical_marks","communication_marks"):
        if key in data and data[key] is not None:
            try:
                data[key] = float(data[key]) if key in ("total_fee","paid_amount","total_marks","obtained_marks","technical_marks","communication_marks") else int(data[key])
            except ValueError:
                raise ValueError(f"{key} must be numeric")
    if "status" in data and data["status"] not in ("Present","Absent","Late"):
        raise ValueError("Status must be Present, Absent or Late")
    if "total_fee" in data and "paid_amount" in data and data["paid_amount"] > data["total_fee"]:
        raise ValueError("Paid amount cannot exceed total fee")
    return data

@log_action
def list_records(entity):
    cfg = ENTITY_CONFIG[entity]
    return fetch_all(cfg["table"], cfg["columns"])

@log_action
def add_record(entity, values):
    cfg = ENTITY_CONFIG[entity]
    return insert_record(cfg["table"], clean_data(entity, values))

@log_action
def edit_record(entity, record_id, values):
    cfg = ENTITY_CONFIG[entity]
    return update_record(cfg["table"], cfg["pk"], int(record_id), clean_data(entity, values))

@log_action
def remove_record(entity, record_id):
    cfg = ENTITY_CONFIG[entity]
    return delete_record(cfg["table"], cfg["pk"], int(record_id))

def attendance_percentage(student_id):
    rows = fetch_all("attendance", ["student_id","status"])
    selected = [r for r in rows if r[0] == int(student_id)]
    if not selected:
        return 0.0
    present = sum(1 for r in selected if r[1] in ("Present","Late"))
    return round(present / len(selected) * 100, 2)

def fee_summary(student_id):
    rows = fetch_all("fee_payments", ["student_id","total_fee","paid_amount"])
    selected = [r for r in rows if r[0] == int(student_id)]
    if not selected:
        return (0.0, 0.0, 0.0)
    total = max(float(r[1]) for r in selected)
    paid = sum(float(r[2]) for r in selected)
    return total, paid, max(total - paid, 0.0)
