"""
User API Routes - CRUD Endpoints
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.schemas import UserCreate, UserUpdate, UserResponse, UserListResponse
from app.interface.user_service import UserService

# Create router
router = APIRouter(
    prefix="/users",
    tags=["users"]
)


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """
    Create a new user
    
    - **name**: User's full name
    - **email**: User's email address (must be unique)
    - **description**: Optional user description
    """
    service = UserService(db)
    return service.create_user(user)


@router.get("/", response_model=UserListResponse)
def get_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Get all users with pagination
    
    - **skip**: Number of records to skip (default: 0)
    - **limit**: Maximum number of records to return (default: 100)
    """
    service = UserService(db)
    users = service.get_all_users(skip=skip, limit=limit)
    total = service.get_total_count()
    return UserListResponse(users=users, total=total)


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    """
    Get a user by ID
    
    - **user_id**: The ID of the user to retrieve
    """
    service = UserService(db)
    return service.get_user(user_id)


@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserUpdate, db: Session = Depends(get_db)):
    """
    Update a user by ID
    
    - **user_id**: The ID of the user to update
    - **name**: (Optional) Updated name
    - **email**: (Optional) Updated email
    - **description**: (Optional) Updated description
    
    Note: Only provided fields will be updated
    """
    service = UserService(db)
    return service.update_user(user_id, user)


@router.delete("/{user_id}", status_code=status.HTTP_200_OK)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    """
    Delete a user by ID
    
    - **user_id**: The ID of the user to delete
    """
    service = UserService(db)
    return service.delete_user(user_id)

