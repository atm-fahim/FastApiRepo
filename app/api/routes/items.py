"""
Item API Routes - CRUD Endpoints (Protected with JWT)
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.schemas import ItemCreate, ItemUpdate, ItemResponse, ItemListResponse
from app.interface.item_service import ItemService
from app.core.dependencies import get_current_active_user
from app.models.database import User

# Create router
router = APIRouter(
    prefix="/items",
    tags=["items"]
)


@router.post("/", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(
    item: ItemCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Create a new item
    
    - **name**: Item name (required)
    - **description**: Item description
    - **sku**: Stock Keeping Unit (required, unique)
    - **price**: Item price (required, must be > 0)
    - **quantity**: Quantity in stock (default: 0)
    - **unit**: Unit of measurement (e.g., "pcs", "kg", "liters")
    - **supplier_id**: Supplier ID (foreign key, optional)
    - **category**: Item category
    - **is_active**: Active status (1=active, 0=inactive, default=1)
    """
    service = ItemService(db)
    return service.create_item(item)


@router.get("/", response_model=ItemListResponse)
def get_items(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return"),
    active_only: bool = Query(False, description="Return only active items"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get all items with pagination
    
    - **skip**: Number of records to skip (default: 0)
    - **limit**: Maximum number of records to return (default: 100, max: 1000)
    - **active_only**: If true, return only active items (default: false)
    """
    service = ItemService(db)
    items = service.get_all_items(skip=skip, limit=limit, active_only=active_only)
    total = service.get_total_count(active_only=active_only)
    return ItemListResponse(items=items, total=total)


@router.get("/search", response_model=List[ItemResponse])
def search_items(
    name: str = Query(..., min_length=1, description="Item name to search for"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Search items by name
    
    - **name**: Name to search for (partial match, case-insensitive)
    - **skip**: Number of records to skip
    - **limit**: Maximum number of records to return
    """
    service = ItemService(db)
    return service.search_items(name, skip=skip, limit=limit)


@router.get("/low-stock", response_model=List[ItemResponse])
def get_low_stock_items(
    threshold: int = Query(10, ge=0, description="Stock threshold"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get items with low stock
    
    - **threshold**: Stock threshold - items with quantity <= threshold (default: 10)
    - **skip**: Number of records to skip
    - **limit**: Maximum number of records to return
    """
    service = ItemService(db)
    return service.get_low_stock_items(threshold=threshold, skip=skip, limit=limit)


@router.get("/by-supplier/{supplier_id}", response_model=List[ItemResponse])
def get_items_by_supplier(
    supplier_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get all items for a specific supplier
    
    - **supplier_id**: Supplier ID
    - **skip**: Number of records to skip
    - **limit**: Maximum number of records to return
    """
    service = ItemService(db)
    return service.get_items_by_supplier(supplier_id, skip=skip, limit=limit)


@router.get("/by-category/{category}", response_model=List[ItemResponse])
def get_items_by_category(
    category: str,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get items by category
    
    - **category**: Category name
    - **skip**: Number of records to skip
    - **limit**: Maximum number of records to return
    """
    service = ItemService(db)
    return service.get_items_by_category(category, skip=skip, limit=limit)


@router.get("/by-price-range", response_model=List[ItemResponse])
def get_items_by_price_range(
    min_price: float = Query(..., ge=0, description="Minimum price"),
    max_price: float = Query(..., ge=0, description="Maximum price"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get items within a price range
    
    - **min_price**: Minimum price (>= 0)
    - **max_price**: Maximum price (>= 0)
    - **skip**: Number of records to skip
    - **limit**: Maximum number of records to return
    """
    if min_price > max_price:
        from fastapi import HTTPException
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="min_price must be less than or equal to max_price"
        )
    service = ItemService(db)
    return service.get_items_by_price_range(min_price, max_price, skip=skip, limit=limit)


@router.get("/{item_id}", response_model=ItemResponse)
def get_item(
    item_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get an item by ID
    
    - **item_id**: The ID of the item to retrieve
    """
    service = ItemService(db)
    return service.get_item(item_id)


@router.put("/{item_id}", response_model=ItemResponse)
def update_item(
    item_id: int, 
    item: ItemUpdate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Update an item by ID
    
    - **item_id**: The ID of the item to update
    - All fields are optional - only provided fields will be updated
    """
    service = ItemService(db)
    return service.update_item(item_id, item)


@router.delete("/{item_id}", status_code=status.HTTP_200_OK)
def delete_item(
    item_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Delete an item by ID
    
    - **item_id**: The ID of the item to delete
    """
    service = ItemService(db)
    return service.delete_item(item_id)

