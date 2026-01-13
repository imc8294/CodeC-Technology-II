
# Secure Authentication System

## Description
A secure authentication system using JWT and bcrypt encryption.
Supports user registration, login, and protected routes.

## Tech Stack
- Python
- Flask
- JWT (PyJWT)
- bcrypt
- PostgreSQL

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Create Database
```sql
CREATE DATABASE auth_db;

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username TEXT UNIQUE,
    password TEXT
);
```

### 3. Run the App
```bash
python app.py
```

## API Endpoints

### Register
POST `/register`
```json
{
  "username": "admin",
  "password": "password123"
}
```

### Login
POST `/login`
Returns JWT token

### Protected Route
GET `/dashboard`
Header:
```
Authorization: Bearer <token>
```
