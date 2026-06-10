from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.student import Student
from schemas.student_schema import StudentCreate

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

@router.post("/",
             summary="Create Student",
             description="Create a new student"
             )
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):

    existing = db.query(Student).filter(
        Student.email == student.email
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    new_student = Student(
        name=student.name,
        email=student.email,
        phone=student.phone,
        department=student.department
    )

    db.add(new_student)
    db.commit()

    return {
        "message": "Student Created"
    }
    
@router.get("/",
            summary="Get All Students",
            description="Retrieve all students with pagintion"
            )
def get_students(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    return db.query(Student).offset(skip).limit(limit).all()    

@router.get("/{student_id}",
            summary="Get Student By ID",
            description="Retrieve a student using ID"
            )
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student Not Found"
        )

    return student

@router.put("/{student_id}",
            summary="Update Student",
            description="Update student details"
            )
def update_student(
    student_id: int,
    data: StudentCreate,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student Not Found"
        )

    student.name = data.name
    student.email = data.email
    student.phone = data.phone
    student.department = data.department

    db.commit()

    return {
        "message": "Student Updated"
    }
    
@router.delete(
    "/{student_id}",
               summary="Delete Student",
               description="Delete a student"
               )
def delete_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student Not Found"
        )

    db.delete(student)
    db.commit()

    return {
        "message": "Student Deleted"
    }    