from db import SessionLocal
from models import Student

session = SessionLocal()

# Add a new student
new_student = Student(name="Alice", age=20)
session.add(new_student)
session.commit()

# Query back
students = session.query(Student).all()
for s in students:
    print(s)