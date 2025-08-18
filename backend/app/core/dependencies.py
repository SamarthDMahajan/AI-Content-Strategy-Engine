from fastapi import Depends, Request
from typing import Dict, Any, Optional, Generator

from app.core.security import oauth2_scheme, get_token_data
from app.core.exceptions import AuthenticationException, ResourceNotFoundException
from app.models.base_models import TokenData, UserBase

# Mock user database (will be replaced with a real database in the future)
MOCK_USERS = {
    "john@example.com": {
        "email": "john@example.com",
        "full_name": "John Doe",
        "hashed_password": "$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW",  # "password123"
        "role": "admin",
        "created_at": "2025-01-01T00:00:00Z"
    },
    "jane@example.com": {
        "email": "jane@example.com",
        "full_name": "Jane Smith",
        "hashed_password": "$2b$12$K7L1OJ45/4Y2nIvhRVpCe.FSmhDdWoXehVzJptJ/op0lSsvqNu/1u",  # "password456"
        "role": "user",
        "created_at": "2025-01-02T00:00:00Z"
    }
}

async def get_current_user(token_data: TokenData = Depends(get_token_data)) -> Dict[str, Any]:
    """
    Get the current user from the database
    """
    email = token_data.email
    user = MOCK_USERS.get(email)
    
    if user is None:
        raise AuthenticationException(detail="User not found")
    
    return user

async def get_current_active_user(current_user: Dict[str, Any] = Depends(get_current_user)) -> Dict[str, Any]:
    """
    Get the current active user
    """
    # In a real implementation, check if the user is active
    return current_user

async def get_current_admin_user(current_user: Dict[str, Any] = Depends(get_current_active_user)) -> Dict[str, Any]:
    """
    Get the current admin user
    """
    if current_user["role"] != "admin":
        raise AuthenticationException(detail="Admin privileges required")
    
    return current_user

async def get_pagination_params(
    page: int = 1,
    page_size: int = 10,
) -> Dict[str, int]:
    """
    Get pagination parameters
    """
    if page < 1:
        page = 1
    
    if page_size < 1:
        page_size = 10
    elif page_size > 100:
        page_size = 100
    
    skip = (page - 1) * page_size
    
    return {
        "skip": skip,
        "limit": page_size,
        "page": page,
        "page_size": page_size
    }

async def get_client_ip(request: Request) -> str:
    """
    Get the client IP address
    """
    if "x-forwarded-for" in request.headers:
        return request.headers["x-forwarded-for"]
    
    if request.client:
        return request.client.host
    
    return "unknown"
