"""
Item Repository - Specific repository for Item model
"""
from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.database import Item
from app.repository.base import BaseRepository


class ItemRepository(BaseRepository[Item]):
    """
    Item Repository extending BaseRepository
    Can add item-specific methods here
    """
    
    def __init__(self, db: Session):
        super().__init__(Item, db)
    
    def get_by_sku(self, sku: str) -> Optional[Item]:
        """Get item by SKU (Stock Keeping Unit)"""
        return self.db.query(Item).filter(Item.sku == sku).first()
    
    def get_by_name(self, name: str) -> Optional[Item]:
        """Get item by name"""
        return self.db.query(Item).filter(Item.name == name).first()
    
    def search_by_name(self, name: str, skip: int = 0, limit: int = 100) -> List[Item]:
        """Search items by name (case-insensitive partial match)"""
        return self.db.query(Item).filter(
            func.lower(Item.name).like(f"%{name.lower()}%")
        ).offset(skip).limit(limit).all()
    
    def get_by_supplier(self, supplier_id: int, skip: int = 0, limit: int = 100) -> List[Item]:
        """Get all items for a specific supplier"""
        return self.db.query(Item).filter(
            Item.supplier_id == supplier_id
        ).offset(skip).limit(limit).all()
    
    def get_by_category(self, category: str, skip: int = 0, limit: int = 100) -> List[Item]:
        """Get items by category"""
        return self.db.query(Item).filter(
            Item.category == category
        ).offset(skip).limit(limit).all()
    
    def get_active_items(self, skip: int = 0, limit: int = 100) -> List[Item]:
        """Get all active items"""
        return self.db.query(Item).filter(
            Item.is_active == 1
        ).offset(skip).limit(limit).all()
    
    def get_low_stock_items(self, threshold: int = 10, skip: int = 0, limit: int = 100) -> List[Item]:
        """Get items with quantity below threshold"""
        return self.db.query(Item).filter(
            Item.quantity <= threshold,
            Item.is_active == 1
        ).offset(skip).limit(limit).all()
    
    def get_by_price_range(self, min_price: float, max_price: float, skip: int = 0, limit: int = 100) -> List[Item]:
        """Get items within a price range"""
        return self.db.query(Item).filter(
            Item.price >= min_price,
            Item.price <= max_price,
            Item.is_active == 1
        ).offset(skip).limit(limit).all()

