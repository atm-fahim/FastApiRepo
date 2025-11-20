"""
Supplier Repository - Specific repository for Supplier model
"""
from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.database import Supplier
from app.repository.base import BaseRepository


class SupplierRepository(BaseRepository[Supplier]):
    """
    Supplier Repository extending BaseRepository
    Can add supplier-specific methods here
    """
    
    def __init__(self, db: Session):
        super().__init__(Supplier, db)
    
    def get_by_email(self, email: str) -> Optional[Supplier]:
        """Get supplier by email address"""
        return self.db.query(Supplier).filter(Supplier.email == email).first()
    
    def get_by_name(self, name: str) -> Optional[Supplier]:
        """Get supplier by name"""
        return self.db.query(Supplier).filter(Supplier.name == name).first()
    
    def search_by_name(self, name: str, skip: int = 0, limit: int = 100) -> List[Supplier]:
        """Search suppliers by name (case-insensitive partial match)"""
        return self.db.query(Supplier).filter(
            func.lower(Supplier.name).like(f"%{name.lower()}%")
        ).offset(skip).limit(limit).all()
    
    def get_active_suppliers(self, skip: int = 0, limit: int = 100) -> List[Supplier]:
        """Get all active suppliers"""
        return self.db.query(Supplier).filter(
            Supplier.is_active == 1
        ).offset(skip).limit(limit).all()
    
    def get_by_city(self, city: str, skip: int = 0, limit: int = 100) -> List[Supplier]:
        """Get suppliers by city"""
        return self.db.query(Supplier).filter(
            Supplier.city == city
        ).offset(skip).limit(limit).all()

