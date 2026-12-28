from pydantic import BaseModel
from typing import Generic, TypeVar, Any

# Generic typecasting
T = TypeVar("T")

class ApiResponse(BaseModel, Generic[T]):
    success: bool = True
    message: str
    data: T | None = None

class ErrorResponse(BaseModel):
    success: bool = False
    message: str
    data: Any | None = None