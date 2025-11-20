# New Features: Item and Supplier Entities

## Overview
Added complete CRUD operations for **Item** and **Supplier** entities with individual models, repositories, interfaces, and API routes.

## 📁 New Files Created

### Models
- **`app/models/database.py`** (updated)
  - Added `Supplier` model with fields: id, name, contact_person, email, phone, address, city, country, is_active, timestamps
  - Added `Item` model with fields: id, name, description, sku, price, quantity, unit, supplier_id (FK), category, is_active, timestamps
  - Established relationship: Supplier ↔ Items (one-to-many)

- **`app/models/schemas.py`** (updated)
  - Added `SupplierBase`, `SupplierCreate`, `SupplierUpdate`, `SupplierResponse`, `SupplierListResponse`
  - Added `ItemBase`, `ItemCreate`, `ItemUpdate`, `ItemResponse`, `ItemListResponse`

### Repositories
- **`app/repository/supplier_repository.py`** (new)
  - Extends `BaseRepository`
  - Methods: `get_by_email()`, `get_by_name()`, `search_by_name()`, `get_active_suppliers()`, `get_by_city()`

- **`app/repository/item_repository.py`** (new)
  - Extends `BaseRepository`
  - Methods: `get_by_sku()`, `get_by_name()`, `search_by_name()`, `get_by_supplier()`, `get_by_category()`, `get_active_items()`, `get_low_stock_items()`, `get_by_price_range()`

### Interfaces/Services
- **`app/interface/supplier_service.py`** (new)
  - Business logic for supplier operations
  - Methods: `create_supplier()`, `get_supplier()`, `get_all_suppliers()`, `update_supplier()`, `delete_supplier()`, `search_suppliers()`
  - Includes validation (unique name/email checks)

- **`app/interface/item_service.py`** (new)
  - Business logic for item operations
  - Methods: `create_item()`, `get_item()`, `get_all_items()`, `update_item()`, `delete_item()`, `search_items()`, `get_items_by_supplier()`, `get_items_by_category()`, `get_low_stock_items()`, `get_items_by_price_range()`
  - Includes validation (unique SKU, supplier existence checks)

### API Routes
- **`app/api/routes/suppliers.py`** (new)
  - `POST /api/suppliers/` - Create supplier
  - `GET /api/suppliers/` - Get all suppliers (with pagination, active_only filter)
  - `GET /api/suppliers/search?name=...` - Search suppliers by name
  - `GET /api/suppliers/{id}` - Get supplier by ID
  - `PUT /api/suppliers/{id}` - Update supplier
  - `DELETE /api/suppliers/{id}` - Delete supplier

- **`app/api/routes/items.py`** (new)
  - `POST /api/items/` - Create item
  - `GET /api/items/` - Get all items (with pagination, active_only filter)
  - `GET /api/items/search?name=...` - Search items by name
  - `GET /api/items/low-stock?threshold=10` - Get low stock items
  - `GET /api/items/by-supplier/{supplier_id}` - Get items by supplier
  - `GET /api/items/by-category/{category}` - Get items by category
  - `GET /api/items/by-price-range?min_price=...&max_price=...` - Get items by price range
  - `GET /api/items/{id}` - Get item by ID
  - `PUT /api/items/{id}` - Update item
  - `DELETE /api/items/{id}` - Delete item

### Main Application
- **`app/main.py`** (updated)
  - Registered `suppliers.router` and `items.router`

## 🔗 Relationships

### Supplier ↔ Item
- **One-to-Many**: One supplier can have many items
- **Foreign Key**: `items.supplier_id` references `suppliers.id`
- **SQLAlchemy Relationship**: 
  - Supplier has `items` relationship
  - Item has `supplier` relationship

## 📊 Database Schema

### Suppliers Table
```sql
CREATE TABLE suppliers (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    contact_person VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20),
    address TEXT,
    city VARCHAR(50),
    country VARCHAR(50),
    is_active INT DEFAULT 1,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_name (name),
    INDEX idx_email (email)
);
```

### Items Table
```sql
CREATE TABLE items (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    sku VARCHAR(50) UNIQUE NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    quantity INT DEFAULT 0,
    unit VARCHAR(20),
    supplier_id INT,
    category VARCHAR(50),
    is_active INT DEFAULT 1,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_name (name),
    INDEX idx_sku (sku),
    INDEX idx_supplier_id (supplier_id),
    INDEX idx_category (category),
    FOREIGN KEY (supplier_id) REFERENCES suppliers(id)
);
```

## 🎯 Key Features

### Supplier Features
- ✅ Full CRUD operations
- ✅ Search by name (case-insensitive)
- ✅ Filter by active status
- ✅ Filter by city
- ✅ Unique name validation
- ✅ Unique email validation

### Item Features
- ✅ Full CRUD operations
- ✅ Search by name (case-insensitive)
- ✅ Filter by active status
- ✅ Filter by supplier
- ✅ Filter by category
- ✅ Low stock alerts
- ✅ Price range filtering
- ✅ Unique SKU validation
- ✅ Supplier relationship validation

## 📝 Example API Usage

### Create Supplier
```bash
POST /api/suppliers/
{
  "name": "ABC Supplies",
  "contact_person": "John Smith",
  "email": "contact@abcsupplies.com",
  "phone": "+1234567890",
  "address": "123 Main St",
  "city": "New York",
  "country": "USA"
}
```

### Create Item
```bash
POST /api/items/
{
  "name": "Laptop",
  "description": "High-performance laptop",
  "sku": "LAP-001",
  "price": 999.99,
  "quantity": 50,
  "unit": "pcs",
  "supplier_id": 1,
  "category": "Electronics"
}
```

### Get Items by Supplier
```bash
GET /api/items/by-supplier/1?skip=0&limit=10
```

### Get Low Stock Items
```bash
GET /api/items/low-stock?threshold=10
```

### Search Items
```bash
GET /api/items/search?name=laptop
```

## 🔧 MySQL Compatibility

All repository methods use MySQL-compatible SQL:
- Case-insensitive search uses `func.lower()` instead of PostgreSQL's `ilike`
- Proper foreign key relationships
- Numeric types for prices (DECIMAL)

## 🚀 Next Steps

1. Run database initialization:
   ```bash
   python init_database.py
   ```

2. Start the application:
   ```bash
   uvicorn app.main:app --reload
   ```

3. Access API documentation:
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## 📚 Architecture Consistency

All new entities follow the same architecture pattern:
- **Models**: SQLAlchemy ORM models + Pydantic schemas
- **Repository**: Data access layer with base CRUD + custom methods
- **Interface/Service**: Business logic layer with validation
- **Routes**: FastAPI endpoints with dependency injection

This ensures consistency and maintainability across the entire application.

