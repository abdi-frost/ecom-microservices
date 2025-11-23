from pydantic import BaseModel, EmailStr, Field
from uuid import UUID
from typing import Optional
from datetime import datetime

# For creating a new user (request body)
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: Optional[str] = Field(default="user")

# For reading user info (response body)
class UserRead(BaseModel):
    id: UUID
    email: EmailStr
    is_active: bool
    role: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True  # Important: lets Pydantic read SQLAlchemy models directly

# Optional: for updating user info
class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    is_active: Optional[bool] = None
    role: Optional[str] = None
