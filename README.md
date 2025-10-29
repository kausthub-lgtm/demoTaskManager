# Task Manager API

A simple RESTful API for managing tasks built with FastAPI.

## Features

- Create tasks with title, description, and completion status
- Retrieve all tasks
- Get a specific task by ID
- Update existing tasks
- Delete tasks

## Requirements

- Python 3.7+
- FastAPI
- Uvicorn

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/demoTaskManager.git
cd demoTaskManager
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install fastapi uvicorn
```

## Running the Application

Start the server with:
```bash
python app.py
```

The API will be available at `http://localhost:8000`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET    | /        | Welcome message |
| GET    | /tasks   | Get all tasks |
| POST   | /tasks   | Create a new task |
| GET    | /tasks/{task_id} | Get a specific task |
| PUT    | /tasks/{task_id} | Update a task |
| DELETE | /tasks/{task_id} | Delete a task |

## API Documentation

FastAPI automatically generates interactive API documentation:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Task Model

```python
{
    "id": int,          # Auto-generated
    "title": string,    # Required
    "description": string,  # Optional
    "completed": boolean    # Default: false
}
```

## Example Usage

### Create a task
```bash
curl -X POST "http://localhost:8000/tasks" -H "Content-Type: application/json" -d '{"title": "Learn FastAPI", "description": "Complete the tutorial"}'
```

### Get all tasks
```bash
curl -X GET "http://localhost:8000/tasks"
```

## License

MIT
