# JWT Token Authentication Guide

## Overview
The API now uses JWT (JSON Web Tokens) for authentication. All protected routes require a valid JWT token in the Authorization header.

## 🔐 Authentication Flow

1. **Register** a new user account
2. **Login** with email and password to get a JWT token
3. **Use the token** in the Authorization header for protected routes

## 📝 API Endpoints

### Public Endpoints (No Authentication Required)
- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login and get JWT token

### Protected Endpoints (Authentication Required)
- `GET /api/auth/me` - Get current user profile
- All `/api/suppliers/*` routes
- All `/api/items/*` routes
- `/api/users/*` routes (currently unprotected, can be added)

## 🚀 Usage Examples

### 1. Register a New User

```bash
POST http://localhost:8000/api/auth/register
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "securepassword123",
  "description": "Software Developer"
}
```

**Response:**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "description": "Software Developer",
  "is_active": 1,
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

### 2. Login and Get Token

```bash
POST http://localhost:8000/api/auth/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "securepassword123"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 3. Use Token in Protected Routes

```bash
GET http://localhost:8000/api/suppliers/
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### 4. Get Current User Profile

```bash
GET http://localhost:8000/api/auth/me
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

## 🔧 Configuration

### Environment Variables

Add to your `.env` file:

```env
# JWT Configuration
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**Important:** 
- Change `SECRET_KEY` to a strong random string in production
- Use environment variables, never hardcode secrets
- Generate a secure key: `openssl rand -hex 32`

### Token Expiration

- Default: 30 minutes
- Configurable via `ACCESS_TOKEN_EXPIRE_MINUTES` in settings
- Token expires after the specified time
- User must login again to get a new token

## 📋 Using with cURL

### Register
```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "password123",
    "description": "Developer"
  }'
```

### Login
```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "password123"
  }'
```

### Access Protected Route
```bash
curl -X GET "http://localhost:8000/api/suppliers/" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

## 🌐 Using with JavaScript/Fetch

```javascript
// Login
const loginResponse = await fetch('http://localhost:8000/api/auth/login', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    email: 'john@example.com',
    password: 'password123'
  })
});

const { access_token } = await loginResponse.json();

// Use token for protected routes
const suppliersResponse = await fetch('http://localhost:8000/api/suppliers/', {
  headers: {
    'Authorization': `Bearer ${access_token}`
  }
});

const suppliers = await suppliersResponse.json();
```

## 🔒 Security Features

1. **Password Hashing**: Passwords are hashed using bcrypt (never stored in plain text)
2. **JWT Tokens**: Secure token-based authentication
3. **Token Validation**: Tokens are validated on every protected request
4. **User Status Check**: Only active users can authenticate
5. **Token Expiration**: Tokens expire after configured time

## 🛠️ Implementation Details

### Password Requirements
- Minimum 6 characters (enforced in schema)
- Stored as bcrypt hash in database
- Never returned in API responses

### Token Structure
- Contains user ID (`sub`) and email
- Signed with secret key
- Includes expiration time

### Protected Routes
Routes are protected using FastAPI's dependency injection:
```python
from app.core.dependencies import get_current_active_user

@router.get("/suppliers/")
def get_suppliers(
    current_user: User = Depends(get_current_active_user)
):
    # Route logic here
```

## ⚠️ Error Responses

### Invalid Credentials
```json
{
  "detail": "Incorrect email or password"
}
```
Status: 401 Unauthorized

### Missing Token
```json
{
  "detail": "Not authenticated"
}
```
Status: 401 Unauthorized

### Invalid/Expired Token
```json
{
  "detail": "Could not validate credentials"
}
```
Status: 401 Unauthorized

### Inactive User
```json
{
  "detail": "User account is inactive"
}
```
Status: 403 Forbidden

## 📚 Testing with Swagger UI

1. Go to http://localhost:8000/docs
2. Click on `/api/auth/login` endpoint
3. Click "Try it out"
4. Enter email and password
5. Click "Execute"
6. Copy the `access_token` from response
7. Click the "Authorize" button (top right)
8. Enter: `Bearer <your_token>`
9. Click "Authorize"
10. Now all protected endpoints will use this token

## 🔄 Token Refresh

Currently, tokens expire after the configured time. To refresh:
1. User must login again to get a new token
2. Future enhancement: Add refresh token endpoint

## 🎯 Best Practices

1. **Store tokens securely**: Use httpOnly cookies or secure storage
2. **Never expose tokens**: Don't log or display tokens
3. **Use HTTPS**: Always use HTTPS in production
4. **Rotate secrets**: Change SECRET_KEY periodically
5. **Monitor tokens**: Log authentication failures
6. **Set appropriate expiration**: Balance security vs. user experience

## 📝 Database Changes

The `users` table now includes:
- `hashed_password` - Bcrypt hashed password
- `is_active` - User active status (1=active, 0=inactive)

**Note:** Existing users without passwords will need to register or update their password.

