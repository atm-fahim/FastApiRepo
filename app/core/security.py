"""
Security utilities for password hashing and JWT token management
"""
from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from app.config.settings import settings

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plain password against a hashed password
    
    This function does NOT decrypt the hashed password.
    Instead, it:
    1. Takes the plain password provided by user
    2. Hashes it using bcrypt with the same salt from the stored hash
    3. Compares the newly created hash with the stored hash
    4. Returns True if they match, False otherwise
    
    Example:
    - User provides: "password123"
    - Stored hash: "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqBWVHxkd0"
    - Function hashes "password123" and compares with stored hash
    - Returns True if hashes match
    
    Args:
        plain_password: Plain text password from user input
        hashed_password: Hashed password stored in database
        
    Returns:
        True if password matches (hashes are identical), False otherwise
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    Hash a password using bcrypt (one-way hashing, NOT encryption)
    
    This is a one-way function - the original password CANNOT be recovered.
    This is by design for security - passwords should never be decryptable.
    
    Process:
    1. Takes plain text password (e.g., "password123")
    2. Generates a random salt
    3. Hashes password + salt using bcrypt algorithm
    4. Returns hash string (e.g., "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqBWVHxkd0")
    
    Example:
    - Input: "password123"
    - Output: "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqBWVHxkd0"
    - The output is stored in database, original password is discarded
    
    Args:
        password: Plain text password to hash
        
    Returns:
        Hashed password string (bcrypt hash with salt)
    """
    return pwd_context.hash(password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Create a JWT access token
    
    Args:
        data: Dictionary containing data to encode in token (typically user info)
        expires_delta: Optional expiration time delta
        
    Returns:
        Encoded JWT token string
    """
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


def decode_access_token(token: str) -> Optional[dict]:
    """
    Decode and verify a JWT access token
    
    Args:
        token: JWT token string
        
    Returns:
        Decoded token payload if valid, None otherwise
    """
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except JWTError:
        return None

