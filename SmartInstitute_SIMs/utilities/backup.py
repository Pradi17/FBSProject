"""Pickle backup example for selected database data."""
import pickle
from pathlib import Path
from database.db import fetch_all

BACKUP_DIR = Path("backups")
BACKUP_DIR.mkdir(exist_ok=True)

def create_backup():
    data = {
        "students": fetch_all("students", ["student_id","full_name","email","phone","gender","course","batch_id","admission_date"]),
        "trainers": fetch_all("trainers", ["trainer_id","name","email","phone","subject"]),
        "batches": fetch_all("batches", ["batch_id","batch_name","course","trainer_id","start_date","end_date"]),
    }
    path = BACKUP_DIR / "institute_backup.pkl"
    with path.open("wb") as file:
        pickle.dump(data, file)
    return path

def read_backup():
    path = BACKUP_DIR / "institute_backup.pkl"
    if not path.exists():
        raise FileNotFoundError("No backup found")
    # Only load pickle files created by this trusted application.
    with path.open("rb") as file:
        return pickle.load(file)
