from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()
enrollments = []

class Student(BaseModel):
    full_name: str
    student_id: str

class Course(BaseModel):
    course_name: str
    credit_hours: int

class Enrollment(BaseModel):
    student: Student
    courses: list[Course]
    scholarship_rate: float = Field(default=0.0)

@app.post("/enroll")
def enroll_student(enrollment: Enrollment):
    total_credit_hours = sum(c.credit_hours for c in enrollment.courses)
    base_tuition = total_credit_hours * 300
    discount = base_tuition * enrollment.scholarship_rate
    tuition_due = base_tuition - discount
    enrollments.append(enrollment)
    return {
        "message": "Enrollment successful!",
        "total_credit_hours": total_credit_hours,
        "tuition_due": tuition_due,
        "enrollment": enrollment
    }

@app.get("/enrollments")
def get_enrollments():
    return enrollments