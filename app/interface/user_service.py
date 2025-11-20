"""
User Service Interface - Business Logic Layer
Acts as an interface between API routes and Repository layer
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.schemas import UserCreate, UserUpdate, UserResponse
from app.repository.user_repository import UserRepository
from fastapi import HTTPException, status


class UserService:
    """
    User Service - Handles business logic for user operations
    This layer sits between the API routes and the repository
    """
    
    def __init__(self, db: Session):
        """Initialize service with database session"""
        self.repository = UserRepository(db)
    
    def create_user(self, user_data: UserCreate) -> UserResponse:
        """
        Create a new user
        
        Args:
            user_data: User creation data
            
        Returns:
            Created user response
            
        Raises:
            HTTPException: If email already exists
        """
        # Check if email already exists
        existing_user = self.repository.get_by_email(user_data.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"User with email {user_data.email} already exists"
            )
        
        # Create user
        user_dict = user_data.model_dump()
        user = self.repository.create(user_dict)
        return UserResponse.model_validate(user)
    
    def get_user(self, user_id: int) -> UserResponse:
        """
        Get user by ID
        
        Args:
            user_id: User ID
            
        Returns:
            User response
            
        Raises:
            HTTPException: If user not found
        """
        user = self.repository.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with ID {user_id} not found"
            )
        return UserResponse.model_validate(user)
    
    def get_all_users(self, skip: int = 0, limit: int = 100) -> List[UserResponse]:
        """
        Get all users with pagination
        
        Args:
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of user responses
        """
        users = self.repository.get_all(skip=skip, limit=limit)
        return [UserResponse.model_validate(user) for user in users]
    
    def update_user(self, user_id: int, user_data: UserUpdate) -> UserResponse:
        """
        Update user by ID
        
        Args:
            user_id: User ID
            user_data: User update data (only provided fields will be updated)
            
        Returns:
            Updated user response
            
        Raises:
            HTTPException: If user not found or email already exists
        """
        # Check if user exists
        user = self.repository.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with ID {user_id} not found"
            )
        
        # Check if email is being updated and if it already exists
        if user_data.email and user_data.email != user.email:
            existing_user = self.repository.get_by_email(user_data.email)
            if existing_user:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"User with email {user_data.email} already exists"
                )
        
        # Update user (only non-None fields)
        update_dict = user_data.model_dump(exclude_unset=True)
        updated_user = self.repository.update(user_id, update_dict)
        return UserResponse.model_validate(updated_user)
    
    def delete_user(self, user_id: int) -> dict:
        """
        Delete user by ID
        
        Args:
            user_id: User ID
            
        Returns:
            Success message
            
        Raises:
            HTTPException: If user not found
        """
        user = self.repository.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"User with ID {user_id} not found"
            )
        
        self.repository.delete(user_id)
        return {"message": f"User with ID {user_id} deleted successfully"}
    
    def get_total_count(self) -> int:
        """Get total number of users"""
        return self.repository.count()

