import os
from typing import Any, Dict, List, Optional, Union
from pydantic import BaseSettings, validator

class Settings(BaseSettings):
    """
    Application settings.
    
    These settings can be overridden with environment variables.
    For example, to override API_V1_STR, set the environment variable API_V1_STR.
    """
    # API settings
    API_V1_STR: str = "/api"
    PROJECT_NAME: str = "ContentAI API"
    PROJECT_DESCRIPTION: str = "API for AI-powered content strategy platform"
    VERSION: str = "1.0.0"
    
    # CORS settings
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8000"]
    
    @validator("BACKEND_CORS_ORIGINS", pre=True)
    def assemble_cors_origins(cls, v: Union[str, List[str]]) -> Union[List[str], str]:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)
    
    # Security settings
    SECRET_KEY: str = os.getenv("SECRET_KEY", "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60  # Increased from 30 to 60 minutes
    
    # Rate limiting
    RATE_LIMIT_PER_MINUTE: int = 60  # 60 requests per minute
    
    # Cache settings
    CACHE_EXPIRATION_SECONDS: int = 300  # 5 minutes
    
    # Pagination settings
    DEFAULT_PAGE_SIZE: int = 10
    MAX_PAGE_SIZE: int = 100
    
    class Config:
        case_sensitive = True
        env_file = ".env"

# Create a global settings object
settings = Settings()
