"""
Supplier Service Interface - Business Logic Layer
Acts as an interface between API routes and Repository layer
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.schemas import SupplierCreate, SupplierUpdate, SupplierResponse
from app.repository.supplier_repository import SupplierRepository
from fastapi import HTTPException, status


class SupplierService:
    """
    Supplier Service - Handles business logic for supplier operations
    This layer sits between the API routes and the repository
    """
    
    def __init__(self, db: Session):
        """Initialize service with database session"""
        self.repository = SupplierRepository(db)
    
    def create_supplier(self, supplier_data: SupplierCreate) -> SupplierResponse:
        """
        Create a new supplier
        
        Args:
            supplier_data: Supplier creation data
            
        Returns:
            Created supplier response
            
        Raises:
            HTTPException: If supplier name already exists
        """
        # Check if supplier name already exists
        existing_supplier = self.repository.get_by_name(supplier_data.name)
        if existing_supplier:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Supplier with name '{supplier_data.name}' already exists"
            )
        
        # Check if email is provided and already exists
        if supplier_data.email:
            existing_email = self.repository.get_by_email(supplier_data.email)
            if existing_email:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Supplier with email {supplier_data.email} already exists"
                )
        
        # Create supplier
        supplier_dict = supplier_data.model_dump()
        supplier = self.repository.create(supplier_dict)
        return SupplierResponse.model_validate(supplier)
    
    def get_supplier(self, supplier_id: int) -> SupplierResponse:
        """
        Get supplier by ID
        
        Args:
            supplier_id: Supplier ID
            
        Returns:
            Supplier response
            
        Raises:
            HTTPException: If supplier not found
        """
        supplier = self.repository.get_by_id(supplier_id)
        if not supplier:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Supplier with ID {supplier_id} not found"
            )
        return SupplierResponse.model_validate(supplier)
    
    def get_all_suppliers(self, skip: int = 0, limit: int = 100, active_only: bool = False) -> List[SupplierResponse]:
        """
        Get all suppliers with pagination
        
        Args:
            skip: Number of records to skip
            limit: Maximum number of records to return
            active_only: If True, return only active suppliers
            
        Returns:
            List of supplier responses
        """
        if active_only:
            suppliers = self.repository.get_active_suppliers(skip=skip, limit=limit)
        else:
            suppliers = self.repository.get_all(skip=skip, limit=limit)
        return [SupplierResponse.model_validate(supplier) for supplier in suppliers]
    
    def update_supplier(self, supplier_id: int, supplier_data: SupplierUpdate) -> SupplierResponse:
        """
        Update supplier by ID
        
        Args:
            supplier_id: Supplier ID
            supplier_data: Supplier update data (only provided fields will be updated)
            
        Returns:
            Updated supplier response
            
        Raises:
            HTTPException: If supplier not found or name/email already exists
        """
        # Check if supplier exists
        supplier = self.repository.get_by_id(supplier_id)
        if not supplier:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Supplier with ID {supplier_id} not found"
            )
        
        # Check if name is being updated and if it already exists
        if supplier_data.name and supplier_data.name != supplier.name:
            existing_supplier = self.repository.get_by_name(supplier_data.name)
            if existing_supplier:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Supplier with name '{supplier_data.name}' already exists"
                )
        
        # Check if email is being updated and if it already exists
        if supplier_data.email and supplier_data.email != supplier.email:
            existing_email = self.repository.get_by_email(supplier_data.email)
            if existing_email:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Supplier with email {supplier_data.email} already exists"
                )
        
        # Update supplier (only non-None fields)
        update_dict = supplier_data.model_dump(exclude_unset=True)
        updated_supplier = self.repository.update(supplier_id, update_dict)
        return SupplierResponse.model_validate(updated_supplier)
    
    def delete_supplier(self, supplier_id: int) -> dict:
        """
        Delete supplier by ID
        
        Args:
            supplier_id: Supplier ID
            
        Returns:
            Success message
            
        Raises:
            HTTPException: If supplier not found
        """
        supplier = self.repository.get_by_id(supplier_id)
        if not supplier:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Supplier with ID {supplier_id} not found"
            )
        
        self.repository.delete(supplier_id)
        return {"message": f"Supplier with ID {supplier_id} deleted successfully"}
    
    def get_total_count(self, active_only: bool = False) -> int:
        """Get total number of suppliers"""
        if active_only:
            return len(self.repository.get_active_suppliers(skip=0, limit=10000))
        return self.repository.count()
    
    def search_suppliers(self, name: str, skip: int = 0, limit: int = 100) -> List[SupplierResponse]:
        """
        Search suppliers by name
        
        Args:
            name: Name to search for
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of matching supplier responses
        """
        suppliers = self.repository.search_by_name(name, skip=skip, limit=limit)
        return [SupplierResponse.model_validate(supplier) for supplier in suppliers]

