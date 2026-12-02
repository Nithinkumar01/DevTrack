# DevTrack – Issue Tracking Backend API

## 1. Project Overview

DevTrack is a Django-based backend application designed to manage and track issues efficiently.

The application provides functionality for managing reporters, creating and organizing issues, and handling different issue priorities.

The project demonstrates backend development concepts using Python and Django, including database models, API development, JSON serialization, request handling, and structured application architecture.

### Key Features

- Manage reporter information.
- Create and manage issues.
- Categorize issues based on priority.
- Handle JSON request and response data.
- Implement backend business logic.
- Organize application code using Django apps.
- Provide API endpoints for client applications.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| Django | Backend web framework |
| JSON | Data exchange format |
| Postman | API testing |
| Git & GitHub | Version control |

## 3. Project Structure

```text
devtrack/
│
├── manage.py
├── db.sqlite3
├── requirements.txt
├── README.md
│
├── devtrack/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
└── issues/
    ├── migrations/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── views.py
    ├── urls.py
    └── tests.py
```

### Main Files

- `manage.py` – Django project management commands.
- `settings.py` – Project configuration and installed applications.
- `urls.py` – Main URL routing.
- `models.py` – Database models and relationships.
- `views.py` – Handles HTTP requests and responses.
- `admin.py` – Django admin configuration.
- `requirements.txt` – Project dependencies.

## 4. Installation and Setup

### Prerequisites

Make sure the following are installed:

- Python 3.10+
- pip
- Git
- VS Code (recommended)

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the Project

```bash
cd devtrack
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate Virtual Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### Step 5: Install Dependencies



```bash
pip install django
```

## 5. How to Run the Server

Start the Django development server:

```bash
python manage.py runserver
```

The application will be available at:

```text
http://127.0.0.1:8000/
```

To access Django Admin:

```text
http://127.0.0.1:8000/admin/
```

Create an admin account using:

```bash
python manage.py createsuperuser
```

## 6. API Endpoints

The application provides endpoints for managing reporters and issues.

| Module | HTTP Method | Functionality |
|---|---|---|
| Reporter | GET | Retrieve reporter information |
| Reporter | POST | Create reporter information |
| Issue | GET | Retrieve issue information |
| Issue | POST | Create a new issue |
| Issue | PUT/PATCH | Update issue information |
| Issue | DELETE | Delete an issue |

**Note:** Update this table with the exact URL paths and HTTP methods implemented in `issues/urls.py` and `issues/views.py`.

## 7. Sample API Request Bodies

The following are illustrative JSON payloads. Adjust field names to match your actual Django models.

### Create Reporter

```json
{
    "name": "John",
    "email": "john@example.com"
}
```

### Create Issue

```json
{
    "title": "Login Page Not Working",
    "description": "Users are unable to log in.",
    "priority": "High",
    "status": "Open",
    "reporter_id": 1
}
```

### Sample JSON Response

```json
{
    "id": 1,
    "title": "Login Page Not Working",
    "description": "Users are unable to log in.",
    "priority": "High",
    "status": "Open",
    "reporter_id": 1
}
```


The project includes the following issue-management models:

- **Reporter:** Stores information about the person reporting an issue.
- **Issue:** Represents the main issue entity.
- **CriticalIssue:** Represents critical-priority issues.
- **LowPriorityIssue:** Represents low-priority issues.

These models are defined in the `issues/models.py` file.

## 9. Testing the APIs

You can test the backend APIs using Postman.

Steps:

1. Start the Django development server.
2. Open Postman.
3. Enter the API endpoint URL.
4. Select the appropriate HTTP method.
5. Select Body → raw → JSON for POST requests.
6. Enter the JSON request body.
7. Click Send.
8. Verify the response and HTTP status code.

## 10. Screenshots

Add screenshots of your application and API testing here.

Suggested screenshots:

1. Django project structure in VS Code.
2. Django server running successfully.
3. GET API response in Postman.
4. POST API request and response.
5. Database records.
6. Django Admin dashboard.



![alt text](image.png)



![alt text](image-1.png)