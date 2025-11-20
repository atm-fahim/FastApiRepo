# FastAPI CRUD Application

A complete FastAPI application implementing CRUD operations with a clean architecture pattern, including Repository pattern, Service/Interface layer, and MySQL database integration.

## 📁 Project Structure

```
fastApiReo/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── config/
│   │   ├── __init__.py
│   │   ├── settings.py         # Application settings and configuration
│   │   └── database.py         # Database connection and session management
│   ├── models/
│   │   ├── __init__.py
│   │   ├── database.py         # SQLAlchemy database models
│   │   └── schemas.py          # Pydantic schemas for request/response validation
│   ├── repository/
│   │   ├── __init__.py
│   │   ├── base.py             # Base repository with common CRUD operations
│   │   └── user_repository.py  # User-specific repository
│   ├── interface/
│   │   ├── __init__.py
│   │   └── user_service.py     # Service/Interface layer for business logic
│   └── api/
│       ├── __init__.py
│       └── routes/
│           ├── __init__.py
│           └── users.py        # API routes/endpoints for CRUD operations
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
└── README.md                   # This file
```

## 🏗️ Architecture Overview

### 1. **Config Layer** (`app/config/`)
- **`settings.py`**: Centralized configuration management using Pydantic Settings
  - Loads environment variables
  - Provides database connection string
  - Application-wide settings
  
- **`database.py`**: Database connection and session management
  - SQLAlchemy engine configuration
  - Session factory (SessionLocal)
  - Database dependency for FastAPI routes
  - Database initialization function

### 2. **Models Layer** (`app/models/`)
- **`database.py`**: SQLAlchemy ORM models
  - Defines database table structure
  - Example: `User` model with fields (id, name, email, description, timestamps)
  
- **`schemas.py`**: Pydantic schemas
  - Request validation (UserCreate, UserUpdate)
  - Response serialization (UserResponse)
  - Data validation and type checking

### 3. **Repository Layer** (`app/repository/`)
- **`base.py`**: Generic base repository
  - Common CRUD operations (Create, Read, Update, Delete)
  - Reusable across all models
  - Methods: `get_by_id()`, `get_all()`, `create()`, `update()`, `delete()`, `count()`
  
- **`user_repository.py`**: User-specific repository
  - Extends base repository
  - Custom methods: `get_by_email()`, `search_by_name()`
  - Direct database access layer

### 4. **Interface/Service Layer** (`app/interface/`)
- **`user_service.py`**: Business logic layer
  - Acts as interface between API routes and repository
  - Handles business rules and validation
  - Error handling and HTTP exceptions
  - Converts between database models and response schemas

### 5. **API Routes Layer** (`app/api/routes/`)
- **`users.py`**: FastAPI route handlers
  - RESTful endpoints for CRUD operations
  - Request/response handling
  - Dependency injection for database sessions

### 6. **Main Application** (`app/main.py`)
- FastAPI app initialization
- Middleware configuration (CORS)
- Router registration
- Startup events

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8+
- MySQL Server installed and running
- pip (Python package manager)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Configure Database

1. Create a MySQL database named `fast_api`:
```sql
CREATE DATABASE fast_api CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

2. Copy `.env.example` to `.env`:
```bash
copy .env.example .env
```

3. Edit `.env` with your MySQL credentials:
```
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=fast_api
```

### Step 3: Initialize Database Tables

Create a Python script or run in Python shell:

```python
from app.config.database import init_db
init_db()
```

Or uncomment the `init_db()` line in `app/main.py` startup event to auto-create tables.

### Step 4: Run the Application

```bash
uvicorn app.main:app --reload
```

The application will be available at:
- **API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📚 API Endpoints

### User CRUD Operations

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/users/` | Create a new user |
| GET | `/api/users/` | Get all users (with pagination) |
| GET | `/api/users/{user_id}` | Get user by ID |
| PUT | `/api/users/{user_id}` | Update user by ID |
| DELETE | `/api/users/{user_id}` | Delete user by ID |

### Example Requests

#### Create User
```bash
POST http://localhost:8000/api/users/
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "description": "Software Developer"
}
```

#### Get All Users
```bash
GET http://localhost:8000/api/users/?skip=0&limit=10
```

#### Get User by ID
```bash
GET http://localhost:8000/api/users/1
```

#### Update User
```bash
PUT http://localhost:8000/api/users/1
Content-Type: application/json

{
  "name": "Jane Doe",
  "email": "jane@example.com"
}
```

#### Delete User
```bash
DELETE http://localhost:8000/api/users/1
```

## 🔑 Key Concepts Explained

### Repository Pattern
- **Purpose**: Separates data access logic from business logic
- **Benefits**: 
  - Easy to test (can mock repositories)
  - Easy to switch databases
  - Centralized data access code
- **Location**: `app/repository/`

### Service/Interface Layer
- **Purpose**: Contains business logic and validation
- **Benefits**:
  - Keeps routes clean
  - Reusable business logic
  - Centralized error handling
- **Location**: `app/interface/`

### Dependency Injection
- FastAPI uses dependency injection for database sessions
- `get_db()` function provides database session to routes
- Automatically handles session cleanup

### Data Flow
```
API Route → Service/Interface → Repository → Database
     ↓              ↓                ↓
  Request      Business Logic    Data Access
     ↓              ↓                ↓
  Response     Validation        SQL Queries
```

## 🛠️ Extending the Application

### Adding a New Model

1. **Create Model** (`app/models/database.py`):
```python
class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    # ... more fields
```

2. **Create Schemas** (`app/models/schemas.py`):
```python
class ProductCreate(BaseModel):
    name: str
    # ... more fields
```

3. **Create Repository** (`app/repository/product_repository.py`):
```python
class ProductRepository(BaseRepository[Product]):
    def __init__(self, db: Session):
        super().__init__(Product, db)
```

4. **Create Service** (`app/interface/product_service.py`):
```python
class ProductService:
    def __init__(self, db: Session):
        self.repository = ProductRepository(db)
    # ... implement methods
```

5. **Create Routes** (`app/api/routes/products.py`):
```python
router = APIRouter(prefix="/products", tags=["products"])
# ... add endpoints
```

6. **Register Router** (`app/main.py`):
```python
app.include_router(products.router, prefix="/api")
```

## 📝 Notes

- **Database Name**: The database name is set to `fast_api` as specified
- **MySQL Driver**: Uses `pymysql` for MySQL connectivity
- **Connection Pooling**: SQLAlchemy handles connection pooling automatically
- **Environment Variables**: All sensitive data should be in `.env` file (not committed to git)
- **Auto-reload**: Use `--reload` flag for development (auto-restarts on code changes)
- **Validation**: Pydantic automatically validates all request/response data
- **Error Handling**: Service layer handles business logic errors and raises appropriate HTTP exceptions

## 🔒 Security Considerations

- Never commit `.env` file to version control
- Use strong database passwords in production
- Configure CORS properly for production (don't use `allow_origins=["*"]`)
- Add authentication/authorization for production use
- Use environment-specific settings

## 📦 Dependencies

- **FastAPI**: Modern, fast web framework
- **SQLAlchemy**: ORM for database operations
- **PyMySQL**: MySQL database driver
- **Pydantic**: Data validation and settings management
- **Uvicorn**: ASGI server to run FastAPI

## 🐛 Troubleshooting

### Database Connection Error
- Verify MySQL is running
- Check database credentials in `.env`
- Ensure database `fast_api` exists
- Check firewall settings

### Import Errors
- Ensure you're in the project root directory
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Check Python path

### Table Creation Issues
- Ensure database exists
- Check user has CREATE TABLE permissions
- Verify SQLAlchemy models are correct

## 📄 License

This project is open source and available for educational purposes.

