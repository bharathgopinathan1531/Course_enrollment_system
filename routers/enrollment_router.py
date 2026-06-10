from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.enrollment import Enrollment
from models.student import Student
from models.course import Course
from schemas.enrollment_schema import EnrollmentCreate
from auth.jwt_handler import admin_only

router = APIRouter(
    prefix="/enrollments",
    tags=["Enrollments"]
)

@router.post("/")
def create_enrollment(
    enrollment: EnrollmentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_only)
):
    student = db.query(Student).filter(
        Student.id == enrollment.student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student Not Found"
        )

    course = db.query(Course).filter(
        Course.id == enrollment.course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course Not Found"
        )

    existing = db.query(Enrollment).filter(
        Enrollment.student_id == enrollment.student_id,
        Enrollment.course_id == enrollment.course_id
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Already Enrolled"
        )

    new_enrollment = Enrollment(
        student_id=enrollment.student_id,
        course_id=enrollment.course_id
    )

    db.add(new_enrollment)
    db.commit()

    return {
        "message": "Enrollment Created"
    }
    
@router.get("/")
def get_enrollments(db: Session = Depends(get_db)):
    return db.query(Enrollment).all()   

@router.get("/{enrollment_id}")
def get_enrollment(enrollment_id: int, db: Session = Depends(get_db)):
    enrollment = db.query(Enrollment).filter(
        Enrollment.id == enrollment_id
    ).first()

    if not enrollment:
        raise HTTPException(
            status_code=404,
            detail="Enrollment Not Found"
        )

    return enrollment

@router.delete("/{enrollment_id}")
def delete_enrollment(enrollment_id: int,
                      db: Session = Depends(get_db)):

    enrollment = db.query(Enrollment).filter(
        Enrollment.id == enrollment_id
    ).first()

    if not enrollment:
        raise HTTPException(
            status_code=404,
            detail="Enrollment Not Found"
        )

    db.delete(enrollment)
    db.commit()

    return {"message": "Enrollment Deleted"}

@router.get("/students/{student_id}/courses")
def get_student_courses(student_id: int, db: Session = Depends(get_db)):

    enrollments = db.query(Enrollment).filter(
        Enrollment.student_id == student_id
    ).all()

    course_ids = [e.course_id for e in enrollments]

    courses = db.query(Course).filter(
        Course.id.in_(course_ids)
    ).all()

    return courses

@router.get("/courses/{course_id}/students")
def get_course_students(course_id: int, db: Session = Depends(get_db)):

    enrollments = db.query(Enrollment).filter(
        Enrollment.course_id == course_id
    ).all()

    student_ids = [e.student_id for e in enrollments]

    students = db.query(Student).filter(
        Student.id.in_(student_ids)
    ).all()

    return students