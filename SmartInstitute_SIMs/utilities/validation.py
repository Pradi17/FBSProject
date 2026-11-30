"""Input validation helpers using regular expressions."""
import re
from datetime import date

EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
PHONE_RE = re.compile(r"^[0-9]{10}$")

def valid_email(value):
    return bool(EMAIL_RE.fullmatch(value.strip()))

def valid_phone(value):
    return bool(PHONE_RE.fullmatch(value.strip()))

def valid_date(value):
    try:
        date.fromisoformat(value.strip())
        return True
    except ValueError:
        return False

def required(value, field):
    if value is None or not str(value).strip():
        raise ValueError(f"{field} is required")
    return str(value).strip()
