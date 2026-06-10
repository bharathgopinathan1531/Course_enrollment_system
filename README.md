# Course Enrollment System API

A backend REST API built with FastAPI for managing Students, Courses, and Enrollments with Authentication, Database Persistence, Docker Support, and Automated Testing.

---

## Features

### Authentication
- User Registration
- User Login
- JWT Token Authentication
- Password Hashing using Passlib + Bcrypt

### Student Management
- Create Student
- Get All Students
- Get Student by ID
- Update Student
- Delete Student

### Course Management
- Create Course
- Get All Courses
- Get Course by ID
- Update Course
- Delete Course

### Enrollment Management
- Create Enrollment
- Get All Enrollments
- Get Enrollment by ID
- Delete Enrollment
- Get Courses by Student
- Get Students by Course

---

## Bonus Features Implemented

### JWT Authentication
- Secure API endpoints using JWT tokens
- User registration and login system

### Pagination
- Supports pagination for list endpoints using:
  - skip
  - limit

Example:

GET /students/?skip=0&limit=10

### Course Search
- Search courses by name

Example:

GET /courses/search?name=python

### Docker Support
- Dockerized FastAPI application
- Easy deployment using Docker containers

### Automated Testing
- Pytest test cases implemented
- API endpoint testing using FastAPI TestClient

---

## Tech Stack

- Python 3.13
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT Authentication
- Passlib (Bcrypt)
- Docker
- Pytest
- HTTPX

---

## Project Structure

```text
Course_enrollment_system/
│
├── routers/
│   ├── auth_router.py
│   ├── student_router.py
│   ├── course_router.py
│   └── enrollment_router.py
│
├── schemas/
│   ├── user_schema.py
│   ├── student_schema.py
│   ├── course_schema.py
│   └── enrollment_schema.py
│
├── services/
│   ├── student_service.py
│   ├── course_service.py
│   └── enrollment_service.py
│
├── tests/
│   ├── test_student.py
│   ├── test_course.py
│   └── test_enrollment.py
│
├── database.py
├── main.py
├── requirements.txt
├── Dockerfile
├── .gitignore
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone <your-github-repository-url>
cd Course_enrollment_system
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
uvicorn main:app --reload
```

Application:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Run Tests

```bash
python -m pytest
```

Expected Output:

```text
3 passed
```

---

## Docker Setup

### Build Docker Image

```bash
docker build -t course-api .
```

### Run Docker Container

```bash
docker run -d -p 8000:8000 --name course-container course-api
```

### Check Running Containers

```bash
docker ps
```

---

## API Endpoints

### Authentication

| Method | Endpoint |
|----------|----------|
| POST | /auth/register |
| POST | /auth/login |

### Students

| Method | Endpoint |
|----------|----------|
| POST | /students/ |
| GET | /students/ |
| GET | /students/{id} |
| PUT | /students/{id} |
| DELETE | /students/{id} |

### Courses

| Method | Endpoint |
|----------|----------|
| POST | /courses/ |
| GET | /courses/ |
| GET | /courses/{id} |
| PUT | /courses/{id} |
| DELETE | /courses/{id} |
| GET | /courses/search |

### Enrollments

| Method | Endpoint |
|----------|----------|
| POST | /enrollments/ |
| GET | /enrollments/ |
| GET | /enrollments/{id} |
| DELETE | /enrollments/{id} |
| GET | /enrollments/students/{student_id}/courses |
| GET | /enrollments/courses/{course_id}/students |

---

## Screenshots Included

- Swagger UI Documentation
- Docker Container Running
- Pytest Test Results

---

## Author

**Bharath G**

FastAPI Backend Development Assignment