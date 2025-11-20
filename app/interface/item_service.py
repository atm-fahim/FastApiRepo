"""
Item Service Interface - Business Logic Layer
Acts as an interface between API routes and Repository layer
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.schemas import ItemCreate, ItemUpdate, ItemResponse
from app.repository.item_repository import ItemRepository
from app.repository.supplier_repository import SupplierRepository
from fastapi import HTTPException, status


class ItemService:
    """
    Item Service - Handles business logic for item operations
    This layer sits between the API routes and the repository
    """
    
    def __init__(self, db: Session):
        """Initialize service with database session"""
        self.repository = ItemRepository(db)
        self.supplier_repository = SupplierRepository(db)
    
    def create_item(self, item_data: ItemCreate) -> ItemResponse:
        """
        Create a new item
        
        Args:
            item_data: Item creation data
            
        Returns:
            Created item response
            
        Raises:
            HTTPException: If SKU already exists or supplier not found
        """
        # Check if SKU already exists
        existing_item = self.repository.get_by_sku(item_data.sku)
        if existing_item:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Item with SKU '{item_data.sku}' already exists"
            )
        
        # Check if supplier exists (if supplier_id is provided)
        if item_data.supplier_id:
            supplier = self.supplier_repository.get_by_id(item_data.supplier_id)
            if not supplier:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Supplier with ID {item_data.supplier_id} not found"
                )
        
        # Create item
        item_dict = item_data.model_dump()
        item = self.repository.create(item_dict)
        return ItemResponse.model_validate(item)
    
    def get_item(self, item_id: int) -> ItemResponse:
        """
        Get item by ID
        
        Args:
            item_id: Item ID
            
        Returns:
            Item response
            
        Raises:
            HTTPException: If item not found
        """
        item = self.repository.get_by_id(item_id)
        if not item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Item with ID {item_id} not found"
            )
        return ItemResponse.model_validate(item)
    
    def get_all_items(self, skip: int = 0, limit: int = 100, active_only: bool = False) -> List[ItemResponse]:
        """
        Get all items with pagination
        
        Args:
            skip: Number of records to skip
            limit: Maximum number of records to return
            active_only: If True, return only active items
            
        Returns:
            List of item responses
        """
        if active_only:
            items = self.repository.get_active_items(skip=skip, limit=limit)
        else:
            items = self.repository.get_all(skip=skip, limit=limit)
        return [ItemResponse.model_validate(item) for item in items]
    
    def update_item(self, item_id: int, item_data: ItemUpdate) -> ItemResponse:
        """
        Update item by ID
        
        Args:
            item_id: Item ID
            item_data: Item update data (only provided fields will be updated)
            
        Returns:
            Updated item response
            
        Raises:
            HTTPException: If item not found, SKU already exists, or supplier not found
        """
        # Check if item exists
        item = self.repository.get_by_id(item_id)
        if not item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Item with ID {item_id} not found"
            )
        
        # Check if SKU is being updated and if it already exists
        if item_data.sku and item_data.sku != item.sku:
            existing_item = self.repository.get_by_sku(item_data.sku)
            if existing_item:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Item with SKU '{item_data.sku}' already exists"
                )
        
        # Check if supplier exists (if supplier_id is being updated)
        if item_data.supplier_id is not None and item_data.supplier_id != item.supplier_id:
            if item_data.supplier_id:  # If not None and not 0
                supplier = self.supplier_repository.get_by_id(item_data.supplier_id)
                if not supplier:
                    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND,
                        detail=f"Supplier with ID {item_data.supplier_id} not found"
                    )
        
        # Update item (only non-None fields)
        update_dict = item_data.model_dump(exclude_unset=True)
        updated_item = self.repository.update(item_id, update_dict)
        return ItemResponse.model_validate(updated_item)
    
    def delete_item(self, item_id: int) -> dict:
        """
        Delete item by ID
        
        Args:
            item_id: Item ID
            
        Returns:
            Success message
            
        Raises:
            HTTPException: If item not found
        """
        item = self.repository.get_by_id(item_id)
        if not item:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Item with ID {item_id} not found"
            )
        
        self.repository.delete(item_id)
        return {"message": f"Item with ID {item_id} deleted successfully"}
    
    def get_total_count(self, active_only: bool = False) -> int:
        """Get total number of items"""
        if active_only:
            return len(self.repository.get_active_items(skip=0, limit=10000))
        return self.repository.count()
    
    def search_items(self, name: str, skip: int = 0, limit: int = 100) -> List[ItemResponse]:
        """
        Search items by name
        
        Args:
            name: Name to search for
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of matching item responses
        """
        items = self.repository.search_by_name(name, skip=skip, limit=limit)
        return [ItemResponse.model_validate(item) for item in items]
    
    def get_items_by_supplier(self, supplier_id: int, skip: int = 0, limit: int = 100) -> List[ItemResponse]:
        """
        Get all items for a specific supplier
        
        Args:
            supplier_id: Supplier ID
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of item responses
            
        Raises:
            HTTPException: If supplier not found
        """
        supplier = self.supplier_repository.get_by_id(supplier_id)
        if not supplier:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Supplier with ID {supplier_id} not found"
            )
        
        items = self.repository.get_by_supplier(supplier_id, skip=skip, limit=limit)
        return [ItemResponse.model_validate(item) for item in items]
    
    def get_items_by_category(self, category: str, skip: int = 0, limit: int = 100) -> List[ItemResponse]:
        """
        Get items by category
        
        Args:
            category: Category name
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of item responses
        """
        items = self.repository.get_by_category(category, skip=skip, limit=limit)
        return [ItemResponse.model_validate(item) for item in items]
    
    def get_low_stock_items(self, threshold: int = 10, skip: int = 0, limit: int = 100) -> List[ItemResponse]:
        """
        Get items with low stock
        
        Args:
            threshold: Stock threshold (items with quantity <= threshold)
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of low stock item responses
        """
        items = self.repository.get_low_stock_items(threshold=threshold, skip=skip, limit=limit)
        return [ItemResponse.model_validate(item) for item in items]
    
    def get_items_by_price_range(self, min_price: float, max_price: float, skip: int = 0, limit: int = 100) -> List[ItemResponse]:
        """
        Get items within a price range
        
        Args:
            min_price: Minimum price
            max_price: Maximum price
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of item responses within price range
        """
        items = self.repository.get_by_price_range(min_price, max_price, skip=skip, limit=limit)
        return [ItemResponse.model_validate(item) for item in items]

