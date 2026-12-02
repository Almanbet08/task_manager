# Task Manager API

A RESTful task management API built with **FastAPI** and **SQLAlchemy 2.0**.

The application allows users to register, authenticate, and manage their personal tasks. Each user can access only their own tasks.

## Technologies

- Python 3.14
- FastAPI
- SQLAlchemy 2.0 (Async)
- SQLite
- Alembic
- Pydantic
- JWT Authentication
- Argon2 Password Hashing
- Docker
- Docker Compose
- Pytest

## Features

### Authentication
- User registration
- User login
- JWT access tokens
- Password hashing with Argon2
- Protected endpoints

### Task Management
- Create tasks
- Retrieve tasks
- Update tasks
- Delete tasks
- Mark tasks as completed
- User-specific task access

### Additional
- Asynchronous database operations
- Database migrations with Alembic
- Request validation with Pydantic
- Basic API tests with Pytest
- Docker containerization

## Installation and Running

### Using Docker Compose

Clone the repository:

```bash
git clone https://github.com/Almanbet08/task_manager
cd task_manager
```

Build and start the application:

```bash
docker compose up --build
```

The API will be available at:

```text
http://localhost:8000
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

### Running Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
uvicorn main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Authenticate user |
| POST | `/tasks` | Create a task |
| GET | `/tasks` | Get user's tasks |
| GET | `/tasks/{task_id}` | Get a specific task |
| PATCH | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

All task endpoints require authentication.

## Testing

Run tests using:

```bash
pytest
```

## License

This project was created for educational and portfolio purposes.
