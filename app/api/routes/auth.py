"""
Authentication API Routes - Login, Register, Profile
"""
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.models.schemas import UserLogin, UserRegister, Token, UserProfile
from app.interface.auth_service import AuthService
from app.core.dependencies import get_current_active_user
from app.models.database import User

# Create router
router = APIRouter(
    prefix="/auth",
    tags=["authentication"]
)


@router.post("/register", response_model=UserProfile, status_code=status.HTTP_201_CREATED)
def register(register_data: UserRegister, db: Session = Depends(get_db)):
    """
    Register a new user
    
    Password Encryption Process:
    1. User provides plain text password (e.g., "password123")
    2. Password is hashed using bcrypt (one-way hash, NOT encryption)
    3. Hashed password is stored in database (e.g., "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqBWVHxkd0")
    4. Original password is NEVER stored - only the hash
    
    - **name**: User's full name
    - **email**: User's email address (must be unique)
    - **password**: User's password (minimum 6 characters) - will be hashed before storage
    - **description**: Optional user description
    """
    service = AuthService(db)
    return service.register(register_data)


@router.post("/login", response_model=Token)
def login(login_data: UserLogin, db: Session = Depends(get_db)):
    """
    Login user and get JWT access token
    
    Password Verification Process (NOT Decryption):
    1. User provides plain text password (e.g., "password123")
    2. System retrieves hashed password from database
    3. System hashes the provided password using the same bcrypt algorithm
    4. System compares the two hashes (NOT decrypting the stored password)
    5. If hashes match, authentication succeeds
    6. If hashes don't match, authentication fails
    
    Note: Passwords are NEVER decrypted - they are hashed (one-way function)
    This is a security best practice - even system administrators cannot see user passwords.
    
    - **email**: User's email address
    - **password**: User's password (will be hashed and compared with stored hash)
    
    Returns a JWT token that should be included in the Authorization header for protected routes:
    ```
    Authorization: Bearer <token>
    ```
    """
    service = AuthService(db)
    return service.login(login_data)


@router.get("/me", response_model=UserProfile)
def get_current_user_profile(current_user: User = Depends(get_current_active_user)):
    """
    Get current authenticated user's profile
    
    Requires valid JWT token in Authorization header
    """
    return UserProfile.model_validate(current_user)

