from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.course import Course
from schemas.course_schema import CourseCreate
from auth.jwt_handler import admin_only

router = APIRouter(
    prefix="/courses",
    tags=["Courses"]
)

@router.post("/")
def create_course(
    course: CourseCreate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_only)
):

    existing = db.query(Course).filter(
        Course.course_code == course.course_code
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Course code already exists"
        )

    new_course = Course(
        course_name=course.course_name,
        course_code=course.course_code,
        instructor=course.instructor,
        duration=course.duration,
        is_active=course.is_active
    )

    db.add(new_course)
    db.commit()

    return {
        "message": "Course Created"
    }
    
@router.get("/")
def get_courses(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    return db.query(Course).offset(skip).limit(limit).all() 

@router.get("/{course_id}")
def get_course(
    course_id: int,
    db: Session = Depends(get_db)
):

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course Not Found"
        )

    return course   

@router.put("/{course_id}")
def update_course(
    course_id: int,
    data: CourseCreate,
    db: Session = Depends(get_db)
):

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course Not Found"
        )

    course.course_name = data.course_name
    course.course_code = data.course_code
    course.instructor = data.instructor
    course.duration = data.duration
    course.is_active = data.is_active

    db.commit()

    return {
        "message": "Course Updated"
    }
    
@router.delete("/{course_id}")
def delete_course(
    course_id: int,
    db: Session = Depends(get_db)
):

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course Not Found"
        )

    db.delete(course)
    db.commit()

    return {
        "message": "Course Deleted"
    }    
    
@router.get("/search")
def search_courses(
    course_name: str = None,
    instructor: str = None,
    db: Session = Depends(get_db)
):
    query = db.query(Course)

    if course_name:
        query = query.filter(
            Course.course_name.contains(course_name)
        )

    if instructor:
        query = query.filter(
            Course.instructor.contains(instructor)
        )

    return query.all()    