from fastapi import FastAPI
from routers.auth_router import router as auth_router
from routers.student_router import router as student_router
from routers.course_router import router as course_router
from routers.enrollment_router import router as enrollment_router

from database import Base, engine

from models.user import User
from models.student import Student
from models.course import Course
from models.enrollment import Enrollment

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Course Enrollment System API",
    description="""
    API for managing Students, Courses and Enrollments.

    Features:
    - CRUD Operations
    - Pagination
    - Course Search
    - Docker Support
    """,
    version="1.0.0",
    contact={
        "name": "Bharath G"
    }
)



app.include_router(auth_router)

app.include_router(student_router)

app.include_router(course_router)

app.include_router(enrollment_router)

@app.get("/")
def home():
    return {"message": "Course Enrollment System"}