"""
User Repository - Specific repository for User model
"""
from typing import Optional, List
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.database import User
from app.repository.base import BaseRepository


class UserRepository(BaseRepository[User]):
    """
    User Repository extending BaseRepository
    Can add user-specific methods here
    """
    
    def __init__(self, db: Session):
        super().__init__(User, db)
    
    def get_by_email(self, email: str) -> Optional[User]:
        """Get user by email address"""
        return self.db.query(User).filter(User.email == email).first()
    
    def search_by_name(self, name: str, skip: int = 0, limit: int = 100) -> List[User]:
        """Search users by name (case-insensitive partial match)"""
        return self.db.query(User).filter(
            func.lower(User.name).like(f"%{name.lower()}%")
        ).offset(skip).limit(limit).all()

