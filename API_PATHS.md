# API Paths Documentation

Complete list of all API endpoints with descriptions, request/response formats, and authentication requirements.

## Base URL
```
http://localhost:8000
```

## API Version
All endpoints use version prefix: `/api/v1/`

## Authentication

Most endpoints require JWT authentication. Include the token in the Authorization header:
```
Authorization: Bearer <your_jwt_token>
```

To get a token, use the `/api/v1/auth/login` endpoint.

---

## 🔐 Authentication Endpoints

### Register User
**POST** `/api/v1/auth/register`

Register a new user account.

**Authentication:** Not required

**Request Body:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "password123",
  "description": "Software Developer"
}
```

**Response:** `201 Created`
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

---

### Login
**POST** `/api/v1/auth/login`

Login and receive JWT access token.

**Authentication:** Not required

**Request Body:**
```json
{
  "email": "john@example.com",
  "password": "password123"
}
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

---

### Get Current User Profile
**GET** `/api/v1/auth/me`

Get the profile of the currently authenticated user.

**Authentication:** Required

**Response:** `200 OK`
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

---

## 👥 User Endpoints

### Create User
**POST** `/api/v1/users/`

Create a new user (without password - for general user management).

**Authentication:** Not required (can be added)

**Request Body:**
```json
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "description": "Manager"
}
```

**Response:** `201 Created`
```json
{
  "id": 2,
  "name": "Jane Doe",
  "email": "jane@example.com",
  "description": "Manager",
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

---

### Get All Users
**GET** `/api/v1/users/`

Get all users with pagination.

**Authentication:** Not required (can be added)

**Query Parameters:**
- `skip` (int, default: 0) - Number of records to skip
- `limit` (int, default: 100) - Maximum number of records to return

**Response:** `200 OK`
```json
{
  "users": [
    {
      "id": 1,
      "name": "John Doe",
      "email": "john@example.com",
      "description": "Developer",
      "created_at": "2024-01-01T00:00:00",
      "updated_at": "2024-01-01T00:00:00"
    }
  ],
  "total": 1
}
```

---

### Get User by ID
**GET** `/api/v1/users/{user_id}`

Get a specific user by ID.

**Authentication:** Not required (can be added)

**Path Parameters:**
- `user_id` (int) - User ID

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "description": "Developer",
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

---

### Update User
**PUT** `/api/v1/users/{user_id}`

Update a user by ID.

**Authentication:** Not required (can be added)

**Path Parameters:**
- `user_id` (int) - User ID

**Request Body:** (All fields optional)
```json
{
  "name": "John Updated",
  "email": "john.updated@example.com",
  "description": "Senior Developer"
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "John Updated",
  "email": "john.updated@example.com",
  "description": "Senior Developer",
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T01:00:00"
}
```

---

### Delete User
**DELETE** `/api/v1/users/{user_id}`

Delete a user by ID.

**Authentication:** Not required (can be added)

**Path Parameters:**
- `user_id` (int) - User ID

**Response:** `200 OK`
```json
{
  "message": "User with ID 1 deleted successfully"
}
```

---

## 🏢 Supplier Endpoints

All supplier endpoints require JWT authentication.

### Create Supplier
**POST** `/api/v1/suppliers/`

Create a new supplier.

**Authentication:** Required

**Request Body:**
```json
{
  "name": "ABC Supplies",
  "contact_person": "John Smith",
  "email": "contact@abcsupplies.com",
  "phone": "+1234567890",
  "address": "123 Main St",
  "city": "New York",
  "country": "USA",
  "is_active": 1
}
```

**Response:** `201 Created`
```json
{
  "id": 1,
  "name": "ABC Supplies",
  "contact_person": "John Smith",
  "email": "contact@abcsupplies.com",
  "phone": "+1234567890",
  "address": "123 Main St",
  "city": "New York",
  "country": "USA",
  "is_active": 1,
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

---

### Get All Suppliers
**GET** `/api/v1/suppliers/`

Get all suppliers with pagination and filters.

**Authentication:** Required

**Query Parameters:**
- `skip` (int, default: 0) - Number of records to skip
- `limit` (int, default: 100, max: 1000) - Maximum number of records
- `active_only` (bool, default: false) - Return only active suppliers

**Response:** `200 OK`
```json
{
  "suppliers": [
    {
      "id": 1,
      "name": "ABC Supplies",
      "contact_person": "John Smith",
      "email": "contact@abcsupplies.com",
      "phone": "+1234567890",
      "address": "123 Main St",
      "city": "New York",
      "country": "USA",
      "is_active": 1,
      "created_at": "2024-01-01T00:00:00",
      "updated_at": "2024-01-01T00:00:00"
    }
  ],
  "total": 1
}
```

---

### Search Suppliers
**GET** `/api/v1/suppliers/search`

Search suppliers by name (case-insensitive partial match).

**Authentication:** Required

**Query Parameters:**
- `name` (string, required) - Name to search for
- `skip` (int, default: 0) - Number of records to skip
- `limit` (int, default: 100, max: 1000) - Maximum number of records

**Example:** `/api/v1/suppliers/search?name=ABC&skip=0&limit=10`

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "ABC Supplies",
    "contact_person": "John Smith",
    "email": "contact@abcsupplies.com",
    "phone": "+1234567890",
    "address": "123 Main St",
    "city": "New York",
    "country": "USA",
    "is_active": 1,
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
]
```

---

### Get Supplier by ID
**GET** `/api/v1/suppliers/{supplier_id}`

Get a specific supplier by ID.

**Authentication:** Required

**Path Parameters:**
- `supplier_id` (int) - Supplier ID

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "ABC Supplies",
  "contact_person": "John Smith",
  "email": "contact@abcsupplies.com",
  "phone": "+1234567890",
  "address": "123 Main St",
  "city": "New York",
  "country": "USA",
  "is_active": 1,
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

---

### Update Supplier
**PUT** `/api/v1/suppliers/{supplier_id}`

Update a supplier by ID.

**Authentication:** Required

**Path Parameters:**
- `supplier_id` (int) - Supplier ID

**Request Body:** (All fields optional)
```json
{
  "name": "ABC Supplies Updated",
  "contact_person": "Jane Smith",
  "phone": "+9876543210"
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "ABC Supplies Updated",
  "contact_person": "Jane Smith",
  "email": "contact@abcsupplies.com",
  "phone": "+9876543210",
  "address": "123 Main St",
  "city": "New York",
  "country": "USA",
  "is_active": 1,
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T01:00:00"
}
```

---

### Delete Supplier
**DELETE** `/api/v1/suppliers/{supplier_id}`

Delete a supplier by ID.

**Authentication:** Required

**Path Parameters:**
- `supplier_id` (int) - Supplier ID

**Response:** `200 OK`
```json
{
  "message": "Supplier with ID 1 deleted successfully"
}
```

---

## 📦 Item Endpoints

All item endpoints require JWT authentication.

### Create Item
**POST** `/api/v1/items/`

Create a new item.

**Authentication:** Required

**Request Body:**
```json
{
  "name": "Laptop",
  "description": "High-performance laptop",
  "sku": "LAP-001",
  "price": 999.99,
  "quantity": 50,
  "unit": "pcs",
  "supplier_id": 1,
  "category": "Electronics",
  "is_active": 1
}
```

**Response:** `201 Created`
```json
{
  "id": 1,
  "name": "Laptop",
  "description": "High-performance laptop",
  "sku": "LAP-001",
  "price": 999.99,
  "quantity": 50,
  "unit": "pcs",
  "supplier_id": 1,
  "category": "Electronics",
  "is_active": 1,
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

---

### Get All Items
**GET** `/api/v1/items/`

Get all items with pagination and filters.

**Authentication:** Required

**Query Parameters:**
- `skip` (int, default: 0) - Number of records to skip
- `limit` (int, default: 100, max: 1000) - Maximum number of records
- `active_only` (bool, default: false) - Return only active items

**Response:** `200 OK`
```json
{
  "items": [
    {
      "id": 1,
      "name": "Laptop",
      "description": "High-performance laptop",
      "sku": "LAP-001",
      "price": 999.99,
      "quantity": 50,
      "unit": "pcs",
      "supplier_id": 1,
      "category": "Electronics",
      "is_active": 1,
      "created_at": "2024-01-01T00:00:00",
      "updated_at": "2024-01-01T00:00:00"
    }
  ],
  "total": 1
}
```

---

### Search Items
**GET** `/api/v1/items/search`

Search items by name (case-insensitive partial match).

**Authentication:** Required

**Query Parameters:**
- `name` (string, required) - Name to search for
- `skip` (int, default: 0) - Number of records to skip
- `limit` (int, default: 100, max: 1000) - Maximum number of records

**Example:** `/api/v1/items/search?name=laptop&skip=0&limit=10`

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "Laptop",
    "description": "High-performance laptop",
    "sku": "LAP-001",
    "price": 999.99,
    "quantity": 50,
    "unit": "pcs",
    "supplier_id": 1,
    "category": "Electronics",
    "is_active": 1,
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
]
```

---

### Get Low Stock Items
**GET** `/api/v1/items/low-stock`

Get items with quantity below threshold.

**Authentication:** Required

**Query Parameters:**
- `threshold` (int, default: 10) - Stock threshold
- `skip` (int, default: 0) - Number of records to skip
- `limit` (int, default: 100, max: 1000) - Maximum number of records

**Example:** `/api/v1/items/low-stock?threshold=10&skip=0&limit=20`

**Response:** `200 OK`
```json
[
  {
    "id": 2,
    "name": "Mouse",
    "description": "Wireless mouse",
    "sku": "MOU-001",
    "price": 29.99,
    "quantity": 5,
    "unit": "pcs",
    "supplier_id": 1,
    "category": "Electronics",
    "is_active": 1,
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
]
```

---

### Get Items by Supplier
**GET** `/api/v1/items/by-supplier/{supplier_id}`

Get all items for a specific supplier.

**Authentication:** Required

**Path Parameters:**
- `supplier_id` (int) - Supplier ID

**Query Parameters:**
- `skip` (int, default: 0) - Number of records to skip
- `limit` (int, default: 100, max: 1000) - Maximum number of records

**Example:** `/api/v1/items/by-supplier/1?skip=0&limit=10`

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "Laptop",
    "description": "High-performance laptop",
    "sku": "LAP-001",
    "price": 999.99,
    "quantity": 50,
    "unit": "pcs",
    "supplier_id": 1,
    "category": "Electronics",
    "is_active": 1,
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
]
```

---

### Get Items by Category
**GET** `/api/v1/items/by-category/{category}`

Get items by category.

**Authentication:** Required

**Path Parameters:**
- `category` (string) - Category name

**Query Parameters:**
- `skip` (int, default: 0) - Number of records to skip
- `limit` (int, default: 100, max: 1000) - Maximum number of records

**Example:** `/api/v1/items/by-category/Electronics?skip=0&limit=10`

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "Laptop",
    "description": "High-performance laptop",
    "sku": "LAP-001",
    "price": 999.99,
    "quantity": 50,
    "unit": "pcs",
    "supplier_id": 1,
    "category": "Electronics",
    "is_active": 1,
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
]
```

---

### Get Items by Price Range
**GET** `/api/v1/items/by-price-range`

Get items within a price range.

**Authentication:** Required

**Query Parameters:**
- `min_price` (float, required) - Minimum price (>= 0)
- `max_price` (float, required) - Maximum price (>= 0)
- `skip` (int, default: 0) - Number of records to skip
- `limit` (int, default: 100, max: 1000) - Maximum number of records

**Example:** `/api/v1/items/by-price-range?min_price=100&max_price=1000&skip=0&limit=10`

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "Laptop",
    "description": "High-performance laptop",
    "sku": "LAP-001",
    "price": 999.99,
    "quantity": 50,
    "unit": "pcs",
    "supplier_id": 1,
    "category": "Electronics",
    "is_active": 1,
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
]
```

---

### Get Item by ID
**GET** `/api/v1/items/{item_id}`

Get a specific item by ID.

**Authentication:** Required

**Path Parameters:**
- `item_id` (int) - Item ID

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "Laptop",
  "description": "High-performance laptop",
  "sku": "LAP-001",
  "price": 999.99,
  "quantity": 50,
  "unit": "pcs",
  "supplier_id": 1,
  "category": "Electronics",
  "is_active": 1,
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

---

### Update Item
**PUT** `/api/v1/items/{item_id}`

Update an item by ID.

**Authentication:** Required

**Path Parameters:**
- `item_id` (int) - Item ID

**Request Body:** (All fields optional)
```json
{
  "name": "Laptop Pro",
  "price": 1299.99,
  "quantity": 75
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "Laptop Pro",
  "description": "High-performance laptop",
  "sku": "LAP-001",
  "price": 1299.99,
  "quantity": 75,
  "unit": "pcs",
  "supplier_id": 1,
  "category": "Electronics",
  "is_active": 1,
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T01:00:00"
}
```

---

### Delete Item
**DELETE** `/api/v1/items/{item_id}`

Delete an item by ID.

**Authentication:** Required

**Path Parameters:**
- `item_id` (int) - Item ID

**Response:** `200 OK`
```json
{
  "message": "Item with ID 1 deleted successfully"
}
```

---

## 📊 Summary Table

| Method | Endpoint | Auth Required | Description |
|--------|----------|---------------|-------------|
| POST | `/api/v1/auth/register` | No | Register new user |
| POST | `/api/v1/auth/login` | No | Login and get token |
| GET | `/api/v1/auth/me` | Yes | Get current user profile |
| POST | `/api/v1/users/` | No | Create user |
| GET | `/api/v1/users/` | No | Get all users |
| GET | `/api/v1/users/{id}` | No | Get user by ID |
| PUT | `/api/v1/users/{id}` | No | Update user |
| DELETE | `/api/v1/users/{id}` | No | Delete user |
| POST | `/api/v1/suppliers/` | Yes | Create supplier |
| GET | `/api/v1/suppliers/` | Yes | Get all suppliers |
| GET | `/api/v1/suppliers/search` | Yes | Search suppliers |
| GET | `/api/v1/suppliers/{id}` | Yes | Get supplier by ID |
| PUT | `/api/v1/suppliers/{id}` | Yes | Update supplier |
| DELETE | `/api/v1/suppliers/{id}` | Yes | Delete supplier |
| POST | `/api/v1/items/` | Yes | Create item |
| GET | `/api/v1/items/` | Yes | Get all items |
| GET | `/api/v1/items/search` | Yes | Search items |
| GET | `/api/v1/items/low-stock` | Yes | Get low stock items |
| GET | `/api/v1/items/by-supplier/{id}` | Yes | Get items by supplier |
| GET | `/api/v1/items/by-category/{category}` | Yes | Get items by category |
| GET | `/api/v1/items/by-price-range` | Yes | Get items by price range |
| GET | `/api/v1/items/{id}` | Yes | Get item by ID |
| PUT | `/api/v1/items/{id}` | Yes | Update item |
| DELETE | `/api/v1/items/{id}` | Yes | Delete item |

---

## 🔗 Additional Endpoints

### Root
**GET** `/`

Health check and API information.

**Response:** `200 OK`
```json
{
  "message": "Welcome to FastAPI CRUD Application",
  "version": "1.0.0",
  "docs": "/docs",
  "api": "/api/v1"
}
```

---

### Health Check
**GET** `/health`

Application health status.

**Response:** `200 OK`
```json
{
  "status": "healthy"
}
```

---

### API Documentation
- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

---

## 📝 Notes

1. **Authentication:** Most endpoints require JWT token in Authorization header
2. **Pagination:** Use `skip` and `limit` query parameters for pagination
3. **Error Responses:** All endpoints return standard HTTP status codes
4. **Content-Type:** Use `application/json` for request bodies
5. **Token Expiration:** JWT tokens expire after 30 minutes (configurable)

