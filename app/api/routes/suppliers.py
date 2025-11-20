"""
Supplier API Routes - CRUD Endpoints (Protected with JWT)
"""
from typing import List
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.schemas import SupplierCreate, SupplierUpdate, SupplierResponse, SupplierListResponse
from app.interface.supplier_service import SupplierService
from app.core.dependencies import get_current_active_user
from app.models.database import User

# Create router
router = APIRouter(
    prefix="/suppliers",
    tags=["suppliers"]
)


@router.post("/", response_model=SupplierResponse, status_code=status.HTTP_201_CREATED)
def create_supplier(
    supplier: SupplierCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Create a new supplier
    
    - **name**: Supplier name (required, unique)
    - **contact_person**: Contact person name
    - **email**: Supplier email address
    - **phone**: Supplier phone number
    - **address**: Supplier address
    - **city**: City
    - **country**: Country
    - **is_active**: Active status (1=active, 0=inactive, default=1)
    """
    service = SupplierService(db)
    return service.create_supplier(supplier)


@router.get("/", response_model=SupplierListResponse)
def get_suppliers(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return"),
    active_only: bool = Query(False, description="Return only active suppliers"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get all suppliers with pagination
    
    - **skip**: Number of records to skip (default: 0)
    - **limit**: Maximum number of records to return (default: 100, max: 1000)
    - **active_only**: If true, return only active suppliers (default: false)
    """
    service = SupplierService(db)
    suppliers = service.get_all_suppliers(skip=skip, limit=limit, active_only=active_only)
    total = service.get_total_count(active_only=active_only)
    return SupplierListResponse(suppliers=suppliers, total=total)


@router.get("/search", response_model=List[SupplierResponse])
def search_suppliers(
    name: str = Query(..., min_length=1, description="Supplier name to search for"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Search suppliers by name
    
    - **name**: Name to search for (partial match, case-insensitive)
    - **skip**: Number of records to skip
    - **limit**: Maximum number of records to return
    """
    service = SupplierService(db)
    return service.search_suppliers(name, skip=skip, limit=limit)


@router.get("/{supplier_id}", response_model=SupplierResponse)
def get_supplier(
    supplier_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get a supplier by ID
    
    - **supplier_id**: The ID of the supplier to retrieve
    """
    service = SupplierService(db)
    return service.get_supplier(supplier_id)


@router.put("/{supplier_id}", response_model=SupplierResponse)
def update_supplier(
    supplier_id: int, 
    supplier: SupplierUpdate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Update a supplier by ID
    
    - **supplier_id**: The ID of the supplier to update
    - All fields are optional - only provided fields will be updated
    """
    service = SupplierService(db)
    return service.update_supplier(supplier_id, supplier)


@router.delete("/{supplier_id}", status_code=status.HTTP_200_OK)
def delete_supplier(
    supplier_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Delete a supplier by ID
    
    - **supplier_id**: The ID of the supplier to delete
    """
    service = SupplierService(db)
    return service.delete_supplier(supplier_id)

