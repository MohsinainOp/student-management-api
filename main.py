
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

# 1. FastAPI application
app = FastAPI(
    title="Student Management API",
    description="My first FastAPI project",
    version="1.0.0"
)


# 2. Temporary database
students = []

next_student_id = 1


# 3. Pydantic model
class Student(BaseModel):

    name: str = Field(min_length=2, max_length=50)

    age: int = Field(gt=0, lt=100)

    email: str

    course: str

    completed: bool = False


# 4. Home endpoint
@app.get("/")
def home():

    return {
        "message": "Welcome to Student Management API",
        "status": "running"
    }


# 5. Health endpoint
@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


# 6. Create student
@app.post("/students", status_code=status.HTTP_201_CREATED)
def create_student(student: Student):

    global next_student_id

    new_student = {
        "id": next_student_id,
        **student.model_dump()
    }

    students.append(new_student)

    next_student_id += 1

    return {
        "message": "Student created successfully",
        "student": new_student
    }


# 7. Get all students
@app.get("/students")
def get_students():

    return {
        "total": len(students),
        "students": students
    }


# 8. Get single student
@app.get("/students/{student_id}")
def get_student(student_id: int):

    for student in students:

        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 9. Update complete student
@app.put("/students/{student_id}")
def update_student(
    student_id: int,
    updated_student: Student
):

    for index, student in enumerate(students):

        if student["id"] == student_id:

            students[index] = {
                "id": student_id,
                **updated_student.model_dump()
            }

            return {
                "message": "Student updated successfully",
                "student": students[index]
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 10. Update selected fields
@app.patch("/students/{student_id}")
def partial_update_student(
    student_id: int,
    student_data: dict
):

    for student in students:

        if student["id"] == student_id:

            allowed_fields = {
                "name", "age", "email",
                "course", "completed"
            }

            for field, value in student_data.items():

                if field not in allowed_fields:
                    raise HTTPException(
                        status_code=400,
                        detail=f"Invalid field: {field}"
                    )

                student[field] = value

            return {
                "message": "Student partially updated",
                "student": student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 11. Delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for index, student in enumerate(students):

        if student["id"] == student_id:

            deleted_student = students.pop(index)

            return {
                "message": "Student deleted successfully",
                "student": deleted_student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 12. Search student by name
@app.get("/students/search/")
def search_student(name: str):

    result = []

    for student in students:

        if name.lower() in student["name"].lower():
            result.append(student)

    return {
        "results": result
    }


# 13. Filter students by age
@app.get("/students/filter/")
def filter_students(min_age: int = 18):

    result = []

    for student in students:

        if student["age"] >= min_age:
            result.append(student)

    return {
        "students": result
    }


# 14. Filter by course
@app.get("/courses/{course_name}/students")
def students_by_course(course_name: str):

    result = []

    for student in students:

        if student["course"].lower() == course_name.lower():
            result.append(student)

    return {
        "course": course_name,
        "students": result
    }


# 15. Count students
@app.get("/students/count")
def student_count():

    return {
        "total_students": len(students)
    }
