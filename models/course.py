from sqlalchemy import Column, Integer, String, Boolean
from database import Base


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    course_name = Column(String)
    course_code = Column(String, unique=True)
    instructor = Column(String)
    duration = Column(String)
    is_active = Column(Boolean, default=True)