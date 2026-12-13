# SpendWise Backend (Django REST Framework)

## Setup
1. python -m venv venv
2. venv\Scripts\activate
3. pip install -r requirements.txt
4. Copy .env.example to .env and fill in the database password
5. Create the database: CREATE DATABASE spendwise CHARACTER SET utf8mb4;
6. python manage.py migrate
7. python manage.py runserver

API docs: http://127.0.0.1:8000/api/docs
Tests: python manage.py test