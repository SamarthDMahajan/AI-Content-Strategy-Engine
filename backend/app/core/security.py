from datetime import datetime, timedelta
from typing import Any, Dict, Optional, Union

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import ValidationError

from app.core.config import settings
from app.models.base_models import TokenData, UserBase

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2 scheme
oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{settings.API_V1_STR}/auth/token")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a password against a hash
    """
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """
    Hash a password
    """
    return pwd_context.hash(password)

def create_access_token(
    subject: Union[str, Any], expires_delta: Optional[timedelta] = None
) -> str:
    """
    Create an access token
    """
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode = {"exp": expire, "sub": str(subject)}
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt

def create_refresh_token(
    subject: Union[str, Any], expires_delta: Optional[timedelta] = None
) -> str:
    """
    Create a refresh token with longer expiration
    """
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        # Refresh token lasts 7 days
        expire = datetime.utcnow() + timedelta(days=7)
    
    to_encode = {"exp": expire, "sub": str(subject), "type": "refresh"}
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt

async def get_token_data(token: str = Depends(oauth2_scheme)) -> TokenData:
    """
    Decode and validate a token
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
        
        # Check if token is a refresh token
        token_type = payload.get("type")
        if token_type == "refresh":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Refresh token cannot be used for authentication",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        token_data = TokenData(email=email)
    except (JWTError, ValidationError):
        raise credentials_exception
    
    return token_data

class RateLimiter:
    """
    Simple in-memory rate limiter
    """
    def __init__(self, limit_per_minute: int = 60):
        self.limit = limit_per_minute
        self.window_size = 60  # 1 minute in seconds
        self.requests = {}  # {ip: [(timestamp, endpoint), ...]}
    
    def is_allowed(self, ip: str, endpoint: str) -> bool:
        """
        Check if a request is allowed based on rate limits
        """
        now = datetime.now().timestamp()
        
        # Initialize if IP not seen before
        if ip not in self.requests:
            self.requests[ip] = []
        
        # Remove old requests outside the window
        self.requests[ip] = [
            (ts, ep) for ts, ep in self.requests[ip] 
            if now - ts < self.window_size
        ]
        
        # Check if limit exceeded
        if len(self.requests[ip]) >= self.limit:
            return False
        
        # Add current request
        self.requests[ip].append((now, endpoint))
        return True

# Create a global rate limiter
rate_limiter = RateLimiter(limit_per_minute=settings.RATE_LIMIT_PER_MINUTE)
