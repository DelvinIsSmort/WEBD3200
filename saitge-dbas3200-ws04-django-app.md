# **Week 4 Workshop: ORM Introduction & Migrations**

**Course:** DBAS 3200 – Data-Driven Application Programming
**Focus:** Define models using an ORM and manage schema changes with migrations.
**Tools:** VS Code, GitHub, PostgreSQL, pgAdmin, Python, SQLAlchemy + Alembic

---

## **Learning Outcomes (supports)**

* **Outcome 1:** Implement a Data Access Layer (DAL) using ORM.
* **Outcome 12:** Connect applications to relational databases.
* **Outcome 14:** Perform CRUD operations using ORM models.

---

## **Workshop Activities**

### **1. Setup ORM & Dependencies**

1. Open your repo (`dbas3200-project`) in **VS Code**.
2. Install ORM + migration tools in your virtual environment:

   ```bash
   pip install sqlalchemy psycopg2 alembic
   ```
3. Create a new folder `/src/week4/` for ORM code.

---

### **2. Define Your First Model (ORM Class)**

Create `models.py` in `/src/week4/`:

```python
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
```

👉 This replaces the raw SQL `CREATE TABLE`. ORM maps Python classes → tables.

---

### **3. Configure Database Connection**

In `db.py`:

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base

DATABASE_URL = "postgresql+psycopg2://postgres:yourpassword@localhost:5432/course_project"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(engine)  # creates tables if not present
```

Run once to create tables:

```bash
python -c "from db import init_db; init_db()"
```

Check pgAdmin → `students` table is now created automatically.

---

### **4. Create & Query Data with ORM**

In `app.py`:

```python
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
```

👉 Run `python app.py` → You should see your inserted student printed out.

---

### **5. Migrations with Alembic**

1. Initialize Alembic:

   ```bash
   alembic init migrations
   ```
2. Configure `alembic.ini`: update `sqlalchemy.url` with your database URL.
3. Edit `migrations/env.py` → import your models:

   ```python
   from models import Base
   target_metadata = Base.metadata
   ```
4. Create a migration after adding a new field:

   Update `models.py`:

   ```python
   email = Column(String(120), unique=True)
   ```

   Then run:

   ```bash
   alembic revision --autogenerate -m "Add email to students"
   alembic upgrade head
   ```

👉 Check pgAdmin → the `students` table now has an `email` column.

---

## **Deliverables**

* Push `/src/week4/` to GitHub containing:

  * `models.py` with at least **two ORM models** (`Student` + one other entity, e.g., `Course`).
  * A working migration file (prove that schema changes were applied).
  * `README.md` update: explain ORM vs raw SQL and how migrations help.

---

## **Reflection (answer in README or LMS)**

1. How does using an ORM differ from writing raw SQL `CREATE TABLE` and `INSERT` statements?
2. What advantages do migrations bring in a multi-developer project?
3. Where could ORM introduce performance issues compared to raw SQL?
4. How do you see ORMs helping you in larger projects (DAL patterns, testability, maintainability)?

---

✅ By the end of Week 4 you will have:

* Created ORM models mapped to PostgreSQL tables,
* Run migrations to evolve your schema safely,
* Inserted and queried records using Python ORM,
* Documented how ORM simplifies database programming.
