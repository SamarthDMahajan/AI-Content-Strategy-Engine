from fastapi import HTTPException, status
from typing import Any, Dict, Optional

class ContentAIException(HTTPException):
    """
    Base exception class for ContentAI API
    """
    def __init__(
        self,
        status_code: int,
        detail: Any = None,
        headers: Optional[Dict[str, str]] = None,
        error_code: str = None
    ):
        super().__init__(status_code=status_code, detail=detail, headers=headers)
        self.error_code = error_code

# Authentication and Authorization Exceptions
class AuthenticationException(ContentAIException):
    """
    Exception raised when authentication fails
    """
    def __init__(
        self,
        detail: str = "Authentication failed",
        headers: Optional[Dict[str, str]] = None
    ):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=detail,
            headers=headers or {"WWW-Authenticate": "Bearer"},
            error_code="AUTHENTICATION_FAILED"
        )

class AuthorizationException(ContentAIException):
    """
    Exception raised when authorization fails
    """
    def __init__(
        self,
        detail: str = "Not authorized to perform this action",
        headers: Optional[Dict[str, str]] = None
    ):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=detail,
            headers=headers,
            error_code="AUTHORIZATION_FAILED"
        )

# Resource Exceptions
class ResourceNotFoundException(ContentAIException):
    """
    Exception raised when a resource is not found
    """
    def __init__(
        self,
        resource_type: str,
        resource_id: Any,
        headers: Optional[Dict[str, str]] = None
    ):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{resource_type} with ID {resource_id} not found",
            headers=headers,
            error_code="RESOURCE_NOT_FOUND"
        )

class ResourceAlreadyExistsException(ContentAIException):
    """
    Exception raised when a resource already exists
    """
    def __init__(
        self,
        resource_type: str,
        identifier: str,
        headers: Optional[Dict[str, str]] = None
    ):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"{resource_type} with {identifier} already exists",
            headers=headers,
            error_code="RESOURCE_ALREADY_EXISTS"
        )

# Validation Exceptions
class ValidationException(ContentAIException):
    """
    Exception raised when validation fails
    """
    def __init__(
        self,
        detail: Any = "Validation failed",
        headers: Optional[Dict[str, str]] = None
    ):
        super().__init__(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=detail,
            headers=headers,
            error_code="VALIDATION_FAILED"
        )

# Rate Limiting Exceptions
class RateLimitExceededException(ContentAIException):
    """
    Exception raised when rate limit is exceeded
    """
    def __init__(
        self,
        detail: str = "Rate limit exceeded",
        headers: Optional[Dict[str, str]] = None
    ):
        super().__init__(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail=detail,
            headers=headers,
            error_code="RATE_LIMIT_EXCEEDED"
        )

# Server Exceptions
class ServerException(ContentAIException):
    """
    Exception raised when a server error occurs
    """
    def __init__(
        self,
        detail: str = "Internal server error",
        headers: Optional[Dict[str, str]] = None
    ):
        super().__init__(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=detail,
            headers=headers,
            error_code="INTERNAL_SERVER_ERROR"
        )

class ServiceUnavailableException(ContentAIException):
    """
    Exception raised when a service is unavailable
    """
    def __init__(
        self,
        service: str,
        detail: str = None,
        headers: Optional[Dict[str, str]] = None
    ):
        super().__init__(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=detail or f"Service {service} is currently unavailable",
            headers=headers,
            error_code="SERVICE_UNAVAILABLE"
        )

# Database Exceptions
class DatabaseException(ContentAIException):
    """
    Exception raised when a database operation fails
    """
    def __init__(
        self,
        detail: str = "Database operation failed",
        headers: Optional[Dict[str, str]] = None
    ):
        super().__init__(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=detail,
            headers=headers,
            error_code="DATABASE_ERROR"
        )
