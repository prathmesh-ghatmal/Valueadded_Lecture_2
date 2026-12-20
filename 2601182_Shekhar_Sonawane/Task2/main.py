from fastapi import FastAPI, HTTPException

app = FastAPI()

students = {
    1: {"name": "Shekhar", "course": "MCA"},
    2: {"name": "Rahul", "course": "BCA"},
    3: {"name": "Priya", "course": "MCA"}
}

@app.get("/students/{student_id}")
def get_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return students[student_id]