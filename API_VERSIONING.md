# API Versioning Guide

## 📌 API Version Prefix

All API endpoints now use version prefix: **`/api/v1/`**

## 🔄 Updated Endpoints

### Before (Old Paths)
```
POST /api/auth/register
POST /api/auth/login
GET  /api/users/
GET  /api/suppliers/
GET  /api/items/
```

### After (New Paths)
```
POST /api/v1/auth/register
POST /api/v1/auth/login
GET  /api/v1/users/
GET  /api/v1/suppliers/
GET  /api/v1/items/
```

## 📋 Complete Endpoint List

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login and get token
- `GET /api/v1/auth/me` - Get current user profile

### Users
- `POST /api/v1/users/` - Create user
- `GET /api/v1/users/` - Get all users
- `GET /api/v1/users/{id}` - Get user by ID
- `PUT /api/v1/users/{id}` - Update user
- `DELETE /api/v1/users/{id}` - Delete user

### Suppliers
- `POST /api/v1/suppliers/` - Create supplier
- `GET /api/v1/suppliers/` - Get all suppliers
- `GET /api/v1/suppliers/search` - Search suppliers
- `GET /api/v1/suppliers/{id}` - Get supplier by ID
- `PUT /api/v1/suppliers/{id}` - Update supplier
- `DELETE /api/v1/suppliers/{id}` - Delete supplier

### Items
- `POST /api/v1/items/` - Create item
- `GET /api/v1/items/` - Get all items
- `GET /api/v1/items/search` - Search items
- `GET /api/v1/items/low-stock` - Get low stock items
- `GET /api/v1/items/by-supplier/{id}` - Get items by supplier
- `GET /api/v1/items/by-category/{category}` - Get items by category
- `GET /api/v1/items/by-price-range` - Get items by price range
- `GET /api/v1/items/{id}` - Get item by ID
- `PUT /api/v1/items/{id}` - Update item
- `DELETE /api/v1/items/{id}` - Delete item

## 🔧 Implementation Details

### Main Application (`app/main.py`)
```python
# All routers now use /api/v1 prefix
app.include_router(auth.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")
app.include_router(suppliers.router, prefix="/api/v1")
app.include_router(items.router, prefix="/api/v1")
```

### OAuth2 Token URL (`app/core/dependencies.py`)
```python
# Updated to match new login endpoint
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/v1/auth/login")
```

## 📝 Usage Examples

### Register User
```bash
POST http://localhost:8000/api/v1/auth/register
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "password123"
}
```

### Login
```bash
POST http://localhost:8000/api/v1/auth/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "password123"
}
```

### Get Suppliers (Protected)
```bash
GET http://localhost:8000/api/v1/suppliers/
Authorization: Bearer <your_jwt_token>
```

## 🎯 Benefits of Versioning

1. **Future Compatibility:** Easy to add v2, v3 without breaking existing clients
2. **Clear API Structure:** Version number makes API evolution clear
3. **Backward Compatibility:** Can maintain multiple versions simultaneously
4. **Industry Standard:** Follows REST API best practices

## 🔄 Migration Guide

If you have existing clients using the old paths:

1. **Update all API calls** to use `/api/v1/` prefix
2. **Update OAuth2 token URL** in client applications
3. **Update documentation** references
4. **Test all endpoints** with new paths

## 📚 Future Versions

When you need to add v2:

```python
# Create new router files for v2
app.include_router(auth_v2.router, prefix="/api/v2")
app.include_router(users_v2.router, prefix="/api/v2")
# ... etc

# Both v1 and v2 can coexist
```

## ✅ Verification

Test the new endpoints:
```bash
# Health check (no version needed)
curl http://localhost:8000/health

# Register (with version)
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"name":"Test","email":"test@example.com","password":"test123"}'
```

