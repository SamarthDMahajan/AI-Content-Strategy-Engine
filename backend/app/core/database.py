from typing import Dict, List, Any, Optional, TypeVar, Generic, Type
from pydantic import BaseModel
import json
from datetime import datetime
from fastapi import HTTPException, status

# Type variable for generic database operations
T = TypeVar('T', bound=BaseModel)

class MockDatabase(Generic[T]):
    """
    A mock database implementation that simulates basic CRUD operations.
    This can be replaced with a real database implementation in the future.
    """
    
    def __init__(self, model_class: Type[T], data: List[Dict[str, Any]] = None):
        self.model_class = model_class
        self.data = data or []
        self.next_id = len(self.data) + 1
    
    def get_all(
        self, 
        skip: int = 0, 
        limit: int = 100, 
        filters: Dict[str, Any] = None
    ) -> List[Dict[str, Any]]:
        """
        Get all items with optional pagination and filtering
        """
        result = self.data
        
        # Apply filters if provided
        if filters:
            for key, value in filters.items():
                if value is not None:
                    if isinstance(value, str):
                        result = [item for item in result if key in item and str(item[key]).lower() == value.lower()]
                    else:
                        result = [item for item in result if key in item and item[key] == value]
        
        # Apply pagination
        return result[skip:skip + limit]
    
    def get_by_id(self, item_id: int) -> Optional[Dict[str, Any]]:
        """
        Get an item by ID
        """
        for item in self.data:
            if item.get("id") == item_id:
                return item
        return None
    
    def create(self, item_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create a new item
        """
        # Validate with Pydantic model
        validated_data = self.model_class(**item_data).dict()
        
        # Add ID and timestamp
        new_item = {
            "id": self.next_id,
            **validated_data,
            "created_at": datetime.now().isoformat()
        }
        
        self.data.append(new_item)
        self.next_id += 1
        
        return new_item
    
    def update(self, item_id: int, item_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Update an existing item
        """
        for i, item in enumerate(self.data):
            if item.get("id") == item_id:
                # Validate with Pydantic model
                validated_data = self.model_class(**{**item, **item_data}).dict()
                
                # Update item
                updated_item = {
                    **item,
                    **validated_data,
                    "updated_at": datetime.now().isoformat()
                }
                
                self.data[i] = updated_item
                return updated_item
        
        return None
    
    def delete(self, item_id: int) -> bool:
        """
        Delete an item by ID
        """
        for i, item in enumerate(self.data):
            if item.get("id") == item_id:
                self.data.pop(i)
                return True
        
        return False
    
    def get_unique_values(self, field: str) -> List[Any]:
        """
        Get unique values for a specific field
        """
        return list(set(item.get(field) for item in self.data if field in item))


class DatabaseManager:
    """
    Manager class for all database instances
    """
    _instances: Dict[str, Any] = {}
    
    @classmethod
    def get_instance(cls, name: str) -> Any:
        """
        Get a database instance by name
        """
        if name not in cls._instances:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=f"Database {name} not initialized"
            )
        
        return cls._instances[name]
    
    @classmethod
    def register_instance(cls, name: str, instance: Any) -> None:
        """
        Register a database instance
        """
        cls._instances[name] = instance
