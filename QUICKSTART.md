# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Create MySQL Database
```sql
CREATE DATABASE fast_api CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### Step 3: Configure Environment
Create a `.env` file in the project root:
```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=fast_api
```

### Step 4: Initialize Database Tables
```bash
python init_database.py
```

### Step 5: Run the Application
```bash
uvicorn app.main:app --reload
```

### Step 6: Test the API
Open your browser and go to:
- **API Docs**: http://localhost:8000/docs
- **API Root**: http://localhost:8000

## 📝 Test with cURL

### Create a User
```bash
curl -X POST "http://localhost:8000/api/users/" \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe", "email": "john@example.com", "description": "Developer"}'
```

### Get All Users
```bash
curl "http://localhost:8000/api/users/"
```

### Get User by ID
```bash
curl "http://localhost:8000/api/users/1"
```

### Update User
```bash
curl -X PUT "http://localhost:8000/api/users/1" \
  -H "Content-Type: application/json" \
  -d '{"name": "Jane Doe"}'
```

### Delete User
```bash
curl -X DELETE "http://localhost:8000/api/users/1"
```

## 🎯 Architecture Flow

```
Client Request
    ↓
API Route (users.py)
    ↓
Service/Interface (user_service.py) - Business Logic
    ↓
Repository (user_repository.py) - Data Access
    ↓
Database (MySQL)
```

## 📚 Key Files

- **`app/main.py`**: Application entry point
- **`app/config/`**: Configuration and database setup
- **`app/models/`**: Database models and schemas
- **`app/repository/`**: Data access layer
- **`app/interface/`**: Business logic layer
- **`app/api/routes/`**: API endpoints

## ⚠️ Troubleshooting

**Database connection error?**
- Check MySQL is running
- Verify `.env` file has correct credentials
- Ensure database `fast_api` exists

**Import errors?**
- Make sure you're in the project root
- Verify all dependencies installed: `pip install -r requirements.txt`

**Port already in use?**
- Change port: `uvicorn app.main:app --reload --port 8001`

