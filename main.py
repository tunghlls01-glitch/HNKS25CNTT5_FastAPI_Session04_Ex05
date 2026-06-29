from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, EmailStr
from typing import Optional
app = FastAPI()
students = []
class Student(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int = Field(..., ge= 15, le= 60)
    phone: str = Field(...,min_length=10, max_length= 11, pattern=r"^\d+$")
    course: str 
    note: Optional[str] = Field(default= None, max_length= 200)
@app.post("/students/register")
def create_students(student: Student):
    student.full_name = student.full_name.strip()
    student.email = student.email.lower()
    for value in students:
        if student.email == value.email:
            raise HTTPException(
                status_code = 400,
                detail="Email đã tồn tại trong hệ thống"
            )
    students.append(student)
    return {
        "message": "Đăng ký học viên thành công",
        "data": student
    }

