"""
Pydantic Schemas for Request/Response Validation
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


# ==================== AUTHENTICATION SCHEMAS ====================

class Token(BaseModel):
    """Schema for JWT token response"""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Schema for token data"""
    user_id: Optional[int] = None


class UserLogin(BaseModel):
    """Schema for user login request"""
    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., min_length=6, description="User password")


class UserRegister(BaseModel):
    """Schema for user registration request"""
    name: str = Field(..., min_length=1, max_length=100, description="User name")
    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., min_length=6, description="User password (minimum 6 characters)")
    description: Optional[str] = Field(None, description="User description")


class UserProfile(BaseModel):
    """Schema for user profile response (without password)"""
    id: int
    name: str
    email: str
    description: Optional[str] = None
    is_active: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# Base Schema
class UserBase(BaseModel):
    """Base schema with common fields"""
    name: str = Field(..., min_length=1, max_length=100, description="User name")
    email: EmailStr = Field(..., description="User email address")
    description: Optional[str] = Field(None, description="User description")


# Create Schema (Request)
class UserCreate(UserBase):
    """Schema for creating a new user"""
    pass


# Update Schema (Request)
class UserUpdate(BaseModel):
    """Schema for updating a user - all fields optional"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[EmailStr] = None
    description: Optional[str] = None


# Response Schema
class UserResponse(UserBase):
    """Schema for user response"""
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True  # For SQLAlchemy model conversion (Pydantic v2)


# List Response Schema
class UserListResponse(BaseModel):
    """Schema for list of users"""
    users: list[UserResponse]
    total: int


# ==================== SUPPLIER SCHEMAS ====================

class SupplierBase(BaseModel):
    """Base schema with common supplier fields"""
    name: str = Field(..., min_length=1, max_length=100, description="Supplier name")
    contact_person: Optional[str] = Field(None, max_length=100, description="Contact person name")
    email: Optional[str] = Field(None, max_length=100, description="Supplier email")
    phone: Optional[str] = Field(None, max_length=20, description="Supplier phone number")
    address: Optional[str] = Field(None, description="Supplier address")
    city: Optional[str] = Field(None, max_length=50, description="City")
    country: Optional[str] = Field(None, max_length=50, description="Country")
    is_active: Optional[int] = Field(1, description="Active status (1=active, 0=inactive)")


class SupplierCreate(SupplierBase):
    """Schema for creating a new supplier"""
    pass


class SupplierUpdate(BaseModel):
    """Schema for updating a supplier - all fields optional"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    contact_person: Optional[str] = Field(None, max_length=100)
    email: Optional[str] = Field(None, max_length=100)
    phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = None
    city: Optional[str] = Field(None, max_length=50)
    country: Optional[str] = Field(None, max_length=50)
    is_active: Optional[int] = None


class SupplierResponse(SupplierBase):
    """Schema for supplier response"""
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class SupplierListResponse(BaseModel):
    """Schema for list of suppliers"""
    suppliers: list[SupplierResponse]
    total: int


# ==================== ITEM SCHEMAS ====================

class ItemBase(BaseModel):
    """Base schema with common item fields"""
    name: str = Field(..., min_length=1, max_length=100, description="Item name")
    description: Optional[str] = Field(None, description="Item description")
    sku: str = Field(..., min_length=1, max_length=50, description="Stock Keeping Unit (unique)")
    price: float = Field(..., gt=0, description="Item price (must be greater than 0)")
    quantity: Optional[int] = Field(0, ge=0, description="Item quantity in stock")
    unit: Optional[str] = Field(None, max_length=20, description="Unit of measurement")
    supplier_id: Optional[int] = Field(None, description="Supplier ID (foreign key)")
    category: Optional[str] = Field(None, max_length=50, description="Item category")
    is_active: Optional[int] = Field(1, description="Active status (1=active, 0=inactive)")


class ItemCreate(ItemBase):
    """Schema for creating a new item"""
    pass


class ItemUpdate(BaseModel):
    """Schema for updating an item - all fields optional"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None
    sku: Optional[str] = Field(None, min_length=1, max_length=50)
    price: Optional[float] = Field(None, gt=0)
    quantity: Optional[int] = Field(None, ge=0)
    unit: Optional[str] = Field(None, max_length=20)
    supplier_id: Optional[int] = None
    category: Optional[str] = Field(None, max_length=50)
    is_active: Optional[int] = None


class ItemResponse(ItemBase):
    """Schema for item response"""
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class ItemListResponse(BaseModel):
    """Schema for list of items"""
    items: list[ItemResponse]
    total: int

