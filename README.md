# Student Management API 🎓

A beginner-friendly REST API built using **Python, FastAPI, and Pydantic**.

This project helped me understand the fundamentals of backend development and how APIs work using FastAPI.

## 🚀 Features

- Create a new student
- Retrieve all students
- Retrieve a student by ID
- Update student information
- Partially update student information
- Delete a student
- Search students by name
- Filter students by age
- Filter students by course
- Count total students
- Health check endpoint
- Input validation using Pydantic
- HTTP error handling

## 🛠️ Technologies Used

- Python
- FastAPI
- Pydantic
- REST API
- Uvicorn

## 📁 Project Structure

```text
student-management-api/
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/student-management-api.git
```

### 2. Open the project folder

```bash
cd student-management-api
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
fastapi dev main.py
```

## 🌐 API Documentation

After running the application, open:

- API Documentation (Swagger UI): http://127.0.0.1:8000/docs
- Alternative Documentation: http://127.0.0.1:8000/redoc
- Home Endpoint: http://127.0.0.1:8000/

## 📌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| POST | `/students` | Create student |
| GET | `/students` | Get all students |
| GET | `/students/{student_id}` | Get student by ID |
| PUT | `/students/{student_id}` | Update complete student |
| PATCH | `/students/{student_id}` | Update selected fields |
| DELETE | `/students/{student_id}` | Delete student |
| GET | `/students/search/?name=Ali` | Search students |
| GET | `/students/filter/?min_age=18` | Filter by age |
| GET | `/courses/{course_name}/students` | Get students by course |
| GET | `/students/count` | Count students |

## 📚 What I Learned

Through this project, I practiced:

- Creating a FastAPI application
- Understanding HTTP methods (GET, POST, PUT, PATCH, DELETE)
- Creating API endpoints
- Working with path and query parameters
- Using Pydantic models
- Request body validation
- Handling HTTP exceptions
- Returning JSON responses
- Performing CRUD operations
- Testing APIs using Swagger UI

## ⚠️ Current Limitations

This is a learning project.

- Uses an in-memory Python list instead of a permanent database.
- Student records are lost when the server restarts.
- Authentication and authorization are not implemented yet.

## 🎯 Future Improvements

- Integrate SQLite or PostgreSQL
- Add SQLAlchemy
- Implement authentication using JWT
- Add better validation for partial updates
- Add automated tests using Pytest
- Organize the project into multiple modules

## 👨‍💻 Author

**YOUR NAME**

Learning Backend Development with Python and FastAPI.

---

⭐ If you find this project useful, feel free to star the repository!
