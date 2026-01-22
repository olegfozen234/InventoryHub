# User Management API

A simple FastAPI project for managing users with full CRUD operations, data validation, and request logging.

## Structure

main.py # main application
models.py # database models
schemas.py # Pydantic schemas for validation
database.py # database setup
middleware.py # logging middleware
requirements.txt


## Installation

```bash
pip install -r requirements.txt
Run
uvicorn main:app --reload
API will be available at http://127.0.0.1:8000
Swagger docs: http://127.0.0.1:8000/docs

Endpoints
GET /users/ - list all users

GET /users/{id} - get user by ID

POST /users/ - create a new user

PUT /users/{id} - update a user

DELETE /users/{id} - delete a user

Features
Full CRUD for users

Data validation (email, username length)

Logging middleware

SQLite database