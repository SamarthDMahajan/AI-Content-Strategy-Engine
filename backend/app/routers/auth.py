from fastapi import APIRouter, Depends, HTTPException, status, Body
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
import json

# Create router
router = APIRouter()

# Security configurations
SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"  # In production, use a proper secret key
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# Mock user database
MOCK_USERS = {
    "john@example.com": {
        "email": "john@example.com",
        "full_name": "John Doe",
        "hashed_password": pwd_context.hash("password123"),
        "role": "admin",
        "created_at": "2025-01-01T00:00:00Z"
    },
    "jane@example.com": {
        "email": "jane@example.com",
        "full_name": "Jane Smith",
        "hashed_password": pwd_context.hash("password456"),
        "role": "user",
        "created_at": "2025-01-02T00:00:00Z"
    }
}

def verify_password(plain_password, hashed_password):
    """
    Verify a password against a hash
    """
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    """
    Hash a password
    """
    return pwd_context.hash(password)

def get_user(email: str):
    """
    Get a user by email
    """
    if email in MOCK_USERS:
        user_dict = MOCK_USERS[email]
        return user_dict
    return None

def authenticate_user(email: str, password: str):
    """
    Authenticate a user
    """
    user = get_user(email)
    if not user:
        return False
    if not verify_password(password, user["hashed_password"]):
        return False
    return user

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """
    Create an access token
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(token: str = Depends(oauth2_scheme)):
    """
    Get the current user from a token
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user = get_user(email)
    if user is None:
        raise credentials_exception
    return user

async def get_current_active_user(current_user: dict = Depends(get_current_user)):
    """
    Get the current active user
    """
    return current_user

@router.post("/token", response_model=Dict[str, str])
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    """
    Login to get an access token
    """
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user["email"]}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/users/me", response_model=Dict[str, Any])
async def read_users_me(current_user: dict = Depends(get_current_active_user)):
    """
    Get the current user's information
    """
    # Remove sensitive information
    user_info = {
        "email": current_user["email"],
        "full_name": current_user["full_name"],
        "role": current_user["role"]
    }
    return user_info

@router.post("/register", response_model=Dict[str, Any])
async def register_user(
    email: str = Body(...),
    password: str = Body(...),
    full_name: str = Body(...)
):
    """
    Register a new user
    """
    # Check if user already exists
    if email in MOCK_USERS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user
    hashed_password = get_password_hash(password)
    new_user = {
        "email": email,
        "full_name": full_name,
        "hashed_password": hashed_password,
        "role": "user",
        "created_at": datetime.utcnow().isoformat()
    }
    
    # In a real implementation, this would be added to a database
    # For now, we'll just return the new user info (without the password)
    user_info = {
        "email": new_user["email"],
        "full_name": new_user["full_name"],
        "role": new_user["role"],
        "created_at": new_user["created_at"]
    }
    
    return user_info

@router.post("/change-password", response_model=Dict[str, str])
async def change_password(
    current_password: str = Body(...),
    new_password: str = Body(...),
    current_user: dict = Depends(get_current_active_user)
):
    """
    Change the current user's password
    """
    # Verify current password
    if not verify_password(current_password, current_user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Incorrect current password"
        )
    
    # Update password
    # In a real implementation, this would update the database
    
    return {"message": "Password updated successfully"}

@router.get("/check-auth", response_model=Dict[str, bool])
async def check_auth(current_user: dict = Depends(get_current_active_user)):
    """
    Check if the user is authenticated
    """
    return {"authenticated": True}

@router.post("/logout", response_model=Dict[str, str])
async def logout():
    """
    Logout the current user
    """
    # In a real implementation with server-side sessions, this would invalidate the session
    # With JWT, the client should simply discard the token
    
    return {"message": "Logged out successfully"}
