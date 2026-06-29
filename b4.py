from fastapi import FastAPI
from pydantic import BaseModel , Field , EmailStr
from typing import Optional

app = FastAPI()

students = [
    {
        "full_name":"Vũ Đức Hoàng",
        "email":"vuduchoang@gmail.com",
        "age":19,
        "course":"FastAPI",
        "phone":"0904421628"

    }
]
class CreateStudents(BaseModel):
    full_name: str = Field(min_length=3)
    email: EmailStr
    age: Optional[int] = None
    course: Optional[str] = None
    phone: Optional[str] = None

@app.get('/')
def get_root():
    return {
        "message":"Hello"
    }

@app.post('/students')
def CreateStudent(student:CreateStudents):
    for user in students:
        if user['email'] == student.email:
            return {
                "detail": "Email đã tồn tại trong hệ thống"
            }
    return {
        "status":"success",
        "message":"Thêm sinh viên thành công",
        "data":student
    }
