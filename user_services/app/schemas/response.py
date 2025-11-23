from pydantic import BaseModel
from typing import Generic, Optional, TypeVar, List

T = TypeVar("T")

class DataResponse(BaseModel, Generic[T]):
    success: bool = True
    data: T
    message: str = "OK"

class ListResponse(BaseModel, Generic[T]):
    success: bool = True
    data: List[T]
    total: int
    limit: int = 100
    page: int = 1
    message: str = "OK"

class ErrorResponse(BaseModel):
    success: bool = False
    error: str
    detail: Optional[str] = None

class ActionResponse(BaseModel):
    success: bool = True
    message: str