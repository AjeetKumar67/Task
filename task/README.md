# Django To-Do List App

A fully functional Django web application with Django REST Framework for managing a To-Do list with CRUD operations and a web interface using templates. Database interactions are implemented using raw SQL queries without ORM or generic viewsets.

## Features

- **CRUD Operations**: Create, Read, Update, Delete tasks
- **API Endpoints**: JSON API for programmatic access
- **Web Interface**: HTML templates for user interaction
- **Database**: SQLite with raw SQL queries
- **Logging**: Comprehensive error logging
- **Testing**: Unit tests for all CRUD operations

## Requirements

- Python 3.8+
- Django 4.2+
- Django REST Framework 3.14+

## Setup Instructions

1. **Clone or download the project**

2. **Install dependencies**
   ```bash
   pip install django djangorestframework
   ```

3. **Navigate to the project directory**
   ```bash
   cd todo_project
   ```

4. **Set up the database**
   ```bash
   python tasks/db_setup.py
   ```

5. **Run migrations (if needed)**
   ```bash
   python manage.py migrate
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Web interface: http://127.0.0.1:8000/
   - API endpoints: http://127.0.0.1:8000/api/tasks/

## API Usage

### Endpoints

- **GET /api/tasks/**: Retrieve all tasks
- **POST /api/tasks/**: Create a new task
- **GET /api/tasks/<id>/**: Retrieve a specific task
- **PUT /api/tasks/<id>/**: Update a specific task
- **DELETE /api/tasks/<id>/**: Delete a specific task

### Example API Requests

**Create a task:**
```bash
curl -X POST http://127.0.0.1:8000/api/tasks/ \
  -H "Content-Type: application/json" \
  -d '{"title": "New Task", "description": "Task description", "due_date": "2023-12-31", "status": "pending"}'
```

**Get all tasks:**
```bash
curl http://127.0.0.1:8000/api/tasks/
```

**Get a specific task (replace <id> with actual task ID):**
```bash
curl http://127.0.0.1:8000/api/tasks/1/
```

**Update a specific task (replace <id> with actual task ID):**
```bash
curl -X PUT http://127.0.0.1:8000/api/tasks/1/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Updated Task", "description": "Updated description", "due_date": "2024-01-15", "status": "completed"}'
```

**Delete a specific task (replace <id> with actual task ID):**
```bash
curl -X DELETE http://127.0.0.1:8000/api/tasks/1/
```

### Complete API Workflow Example

```bash
# 1. Create a new task
curl -X POST http://127.0.0.1:8000/api/tasks/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn Django", "description": "Complete Django tutorial", "due_date": "2024-01-31", "status": "pending"}'

# 2. Get all tasks to see the created task
curl http://127.0.0.1:8000/api/tasks/

# 3. Update the task (assuming ID is 1)
curl -X PUT http://127.0.0.1:8000/api/tasks/1/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn Django REST Framework", "description": "Complete DRF tutorial", "due_date": "2024-02-15", "status": "in_progress"}'

# 4. Get the updated task
curl http://127.0.0.1:8000/api/tasks/1/

# 5. Delete the task
curl -X DELETE http://127.0.0.1:8000/api/tasks/1/

# 6. Verify deletion (should return 404)
curl http://127.0.0.1:8000/api/tasks/1/
```

## Template Navigation

- **Task List**: http://127.0.0.1:8000/ - View all tasks
- **Add Task**: http://127.0.0.1:8000/tasks/new/ - Form to add a new task
- **Edit Task**: http://127.0.0.1:8000/tasks/<id>/edit/ - Form to edit an existing task
- **Delete Task**: Use the delete button on the task list

## Testing

Run the test suite:
```bash
python manage.py test tasks
```

### API Testing with Postman

Import the `api_collection.json` file into Postman to test all API endpoints. The collection includes:

- Get All Tasks
- Create a Task
- Get Specific Task
- Update a Task
- Delete a Task

Set the `base_url` variable to `http://127.0.0.1:8000` and `task_id` to a valid task ID for testing.

## Project Structure

```
todo_project/
├── todo_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── tasks/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── db_setup.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   ├── views.py
│   └── templates/
│       └── tasks/
│           ├── task_list.html
│           └── task_form.html
├── db.sqlite3
├── manage.py
└── README.md
```

## Database Schema

The `tasks` table has the following structure:
- `id`: INTEGER PRIMARY KEY AUTOINCREMENT
- `title`: TEXT NOT NULL
- `description`: TEXT
- `due_date`: DATE
- `status`: TEXT DEFAULT 'pending'

## Notes

- Database interactions use raw SQL queries as per requirements
- No Django ORM models are used
- Error handling and logging are implemented throughout the application
- The application uses Bootstrap for styling the web interface