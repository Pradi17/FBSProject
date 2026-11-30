"""Small OOP examples used by the project."""
from dataclasses import dataclass

@dataclass
class Student:
    full_name: str
    email: str
    phone: str
    course: str

    def display_name(self):
        return self.full_name.strip().title()

class Person:
    def __init__(self, name, email):
        self.name = name
        self.email = email

class Trainer(Person):
    def __init__(self, name, email, subject):
        super().__init__(name, email)
        self.subject = subject

    def role(self):
        return "Trainer"

class StudentAccount(Person):
    def role(self):
        return "Student"
