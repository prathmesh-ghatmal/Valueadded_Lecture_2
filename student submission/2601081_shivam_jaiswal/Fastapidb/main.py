
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import Column, Integer, String
from pydantic import BaseModel

from database import engine, SessionLocal, Base

app = FastAPI()

# Pydantic model for JSON input
class StudentInput(BaseModel):
    name: str
    age: int
    course: str


# Student database table
class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    age = Column(Integer)
    course = Column(String)


# Create table
Base.metadata.create_all(bind=engine)


# Database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Home endpoint
@app.get("/")
def home():
    return {"message": "Database Connected Successfully"}


# POST - Add student using JSON
@app.post("/students")
def add_student(data: StudentInput, db: Session = Depends(get_db)):

    student = Student(
        name=data.name,
        age=data.age,
        course=data.course
    )

    db.add(student)
    db.commit()
    db.refresh(student)

    return {
        "message": "Student Added Successfully",
        "student_id": student.id,
        "name": student.name
    }


# GET - Fetch all students
@app.get("/students")
def get_students(db: Session = Depends(get_db)):
    return db.query(Student).all()


# GET - Fetch student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):
    return db.query(Student).filter(
        Student.id == student_id
    ).first()


# DELETE - Delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if student:
        db.delete(student)
        db.commit()
        return {"message": "Student Deleted Successfully"}

    return {"message": "Student Not Found"}
