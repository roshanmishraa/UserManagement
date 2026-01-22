# UserManagement - Django REST API Project

A Django REST Framework application for managing user data with full CRUD operations, built as part of a technical assessment.

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [API Endpoints](#api-endpoints)
- [Testing the API](#testing-the-api)
- [Admin Panel](#admin-panel)
- [Important Notes](#important-notes)

## 🎯 Overview

This project implements a User Management REST API with Django and Django REST Framework. It provides endpoints to create, retrieve, update, and delete user records with proper validation and serialization.

## ✨ Features

- **Full CRUD Operations**: Create, Read, Update, and Delete users
- **Django REST Framework**: RESTful API with browsable interface
- **Data Validation**: Email and username uniqueness validation (case-insensitive)
- **Serializers**: Proper data serialization and deserialization
- **ViewSets & Routers**: Clean URL routing using DRF routers
- **Admin Panel**: Django admin integration for user management
- **Pagination**: Built-in pagination for user lists

## 🛠 Tech Stack

- **Python**: 3.11
- **Django**: 5.2.10
- **Django REST Framework**: 3.16.1
- **Database**: SQLite (default)
- **Additional Libraries**: 
  - grpcio 1.76.0 (for optional gRPC integration)
  - grpcio-tools 1.76.0

## 📁 Project Structure

```
UserManagement/
├── umvenv/                      # Virtual environment
├── UserManagement/              # Django project configuration
│   ├── __init__.py
│   ├── settings.py             # Project settings
│   ├── urls.py                 # Main URL configuration
│   ├── asgi.py
│   └── wsgi.py
├── user_app/                    # Main application
│   ├── migrations/             # Database migrations
│   ├── __init__.py
│   ├── admin.py               # Admin panel configuration
│   ├── apps.py                # App configuration
│   ├── models.py              # User model
│   ├── serializers.py         # DRF serializers
│   ├── views.py               # ViewSets
│   ├── urls.py                # App URL routing
│   └── tests.py
├── manage.py                   # Django management script
├── db.sqlite3                  # SQLite database
└── requirements.txt            # Project dependencies
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)

### Step 1: Clone the Repository
```bash
git clone <your-repository-url>
cd UserManagement
```

### Step 2: Create Virtual Environment
```bash
# Create virtual environment
python -m venv umvenv

# Activate virtual environment
# On Windows:
umvenv\Scripts\activate

# On Linux/Mac:
source umvenv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Superuser (Optional)
```bash
python manage.py createsuperuser
```
Follow the prompts to set username, email, and password.

### Step 6: Run Development Server
```bash
python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/`

## 🔌 API Endpoints

### Base URL: `http://127.0.0.1:8000/api/`

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/users/` | List all users (paginated) |
| POST | `/api/users/` | Create a new user |
| GET | `/api/users/{id}/` | Retrieve a specific user |
| PUT | `/api/users/{id}/` | Update a user (full update) |
| PATCH | `/api/users/{id}/` | Partially update a user |
| DELETE | `/api/users/{id}/` | Delete a user |

### User Model Fields

```json
{
    "id": 1,
    "username": "johndoe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "date_joined": "2026-01-22T05:44:44.235130Z"
}
```

**Field Constraints:**
- `username`: Required, unique, max 150 characters
- `email`: Required, unique, valid email format
- `first_name`: Required, max 150 characters
- `last_name`: Required, max 150 characters
- `date_joined`: Auto-generated (read-only)

## 🧪 Testing the API

### Using Django REST Framework Browsable API

1. Navigate to `http://127.0.0.1:8000/api/users/` in your browser
2. You'll see the DRF browsable interface
3. Use the HTML form at the bottom to POST new users

### Using cURL

**Create a user:**
```bash
curl -X POST http://127.0.0.1:8000/api/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

**List all users:**
```bash
curl http://127.0.0.1:8000/api/users/
```

**Get a specific user:**
```bash
curl http://127.0.0.1:8000/api/users/1/
```

**Update a user:**
```bash
curl -X PUT http://127.0.0.1:8000/api/users/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "email": "john.updated@example.com",
    "first_name": "Johnny",
    "last_name": "Doe"
  }'
```

**Delete a user:**
```bash
curl -X DELETE http://127.0.0.1:8000/api/users/1/
```

### Using Postman or Thunder Client

Import the following base URL: `http://127.0.0.1:8000/api/`

Set the Content-Type header to `application/json` for POST/PUT/PATCH requests.

## 👨‍💼 Admin Panel

Access the Django admin panel at: `http://127.0.0.1:8000/admin/`

Login with the superuser credentials you created.

You can:
- View all users in a list
- Add new users
- Edit existing users
- Delete users
- Search users by username or email
- Filter users by date joined

## 📝 Important Notes

### Why `user_app` instead of `users`?

The app is named `user_app` instead of the originally specified `users` due to a Python module naming conflict. Python has a built-in `users` module which causes import conflicts. This is a common Django practice and doesn't affect functionality.

### Database

The project uses SQLite as the default database (`db.sqlite3`). For production, consider using PostgreSQL or MySQL.

### Settings Configuration

Key settings in `UserManagement/settings.py`:

```python
INSTALLED_APPS = [
    # ...
    'rest_framework',
    'user_app',
]

REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10
}
```

## 📦 Requirements

```
asgiref==3.11.0
Django==5.2.10
djangorestframework==3.16.1
grpcio==1.76.0
grpcio-tools==1.76.0
protobuf==6.33.4
sqlparse==0.5.5
typing_extensions==4.15.0
tzdata==2025.3
```

## 🎓 Project Context

This project was developed as part of a technical assessment to demonstrate:
- Django project setup and configuration
- Django REST Framework implementation
- Model-Serializer-ViewSet architecture
- API endpoint design and implementation
- Data validation and error handling
- Admin panel customization

## 🤝 Contributing

This is an assessment project. For any questions or suggestions, please reach out.

## 📄 License

This project is created for educational and assessment purposes.

---

**Developed by:** Roshan Mishra 
**Date:** January 2026  
**Python Version:** 3.11  
**Django Version:** 5.2.10