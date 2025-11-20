"""
Authentication Service Interface - Business Logic Layer
Handles user authentication, registration, and token management
"""
from sqlalchemy.orm import Session
from app.models.schemas import UserLogin, UserRegister, Token, UserProfile
from app.repository.user_repository import UserRepository
from app.core.security import verify_password, get_password_hash, create_access_token
from app.config.settings import settings
from fastapi import HTTPException, status
from datetime import timedelta


class AuthService:
    """
    Authentication Service - Handles authentication business logic
    """
    
    def __init__(self, db: Session):
        """Initialize service with database session"""
        self.repository = UserRepository(db)
    
    def authenticate_user(self, email: str, password: str):
        """
        Authenticate a user with email and password
        
        Password Verification Process (NOT Decryption):
        1. User provides plain text password (e.g., "password123")
        2. System retrieves hashed password from database
        3. System hashes the provided password using bcrypt
        4. System compares the two hashes
        5. If hashes match → authentication succeeds
        6. If hashes don't match → authentication fails
        
        Important: Passwords are NEVER decrypted. We compare hashes, not decrypt.
        This is why even system admins cannot see user passwords.
        
        Args:
            email: User email
            password: Plain text password (will be hashed and compared)
            
        Returns:
            User object if authentication successful, None otherwise
        """
        # Get user from database
        user = self.repository.get_by_email(email)
        if not user:
            return None
        
        # Check if user has a password set
        if not user.hashed_password:
            return None
        
        # VERIFICATION STEP: Hash the provided password and compare with stored hash
        # This does NOT decrypt the stored password - it creates a new hash and compares
        # verify_password() uses bcrypt to hash the input and compare with stored hash
        if not verify_password(password, user.hashed_password):
            return None
        
        # Check if user account is active
        if user.is_active != 1:
            return None
        
        return user
    
    def login(self, login_data: UserLogin) -> Token:
        """
        Login user and generate JWT token
        
        Args:
            login_data: Login credentials
            
        Returns:
            Token object with access token
            
        Raises:
            HTTPException: If credentials are invalid
        """
        user = self.authenticate_user(login_data.email, login_data.password)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Create access token
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user.id, "email": user.email},
            expires_delta=access_token_expires
        )
        
        return Token(access_token=access_token, token_type="bearer")
    
    def register(self, register_data: UserRegister) -> UserProfile:
        """
        Register a new user
        
        Password Encryption/Hashing Process:
        1. Receives plain text password from user (e.g., "password123")
        2. Calls get_password_hash() which uses bcrypt to create a one-way hash
        3. Stores the hashed password in database
        4. Original password is NEVER stored - only the hash
        
        Example:
        - Input password: "password123"
        - Hashed output: "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqBWVHxkd0"
        - Only the hash is stored in database
        
        Args:
            register_data: User registration data
            
        Returns:
            User profile (without password - password hash is never returned)
            
        Raises:
            HTTPException: If email already exists
        """
        # Check if user already exists
        existing_user = self.repository.get_by_email(register_data.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # ENCRYPTION/HASHING STEP: Convert plain password to bcrypt hash
        # This is a one-way operation - the original password cannot be recovered
        hashed_password = get_password_hash(register_data.password)
        
        # Create user with hashed password (original password is discarded)
        user_dict = {
            "name": register_data.name,
            "email": register_data.email,
            "hashed_password": hashed_password,  # Store hash, not plain password
            "description": register_data.description,
            "is_active": 1
        }
        
        user = self.repository.create(user_dict)
        return UserProfile.model_validate(user)
    
    def get_user_profile(self, user_id: int) -> UserProfile:
        """
        Get user profile by ID
        
        Args:
            user_id: User ID
            
        Returns:
            User profile
            
        Raises:
            HTTPException: If user not found
        """
        user = self.repository.get_by_id(user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return UserProfile.model_validate(user)

