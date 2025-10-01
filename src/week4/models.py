from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer)

    def __repr__(self):
        return f"<Student(id={self.id}, name='{self.name}', age={self.age})>"
email = Column(String(120), unique=True)