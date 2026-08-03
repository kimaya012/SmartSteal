from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# Register

class RegisterRequest(BaseModel):
    username: str = Field(min_length=3, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


# Login

class LoginRequest(BaseModel):
    email: EmailStr
    password: str


# Refresh Token Request

class RefreshTokenRequest(BaseModel):
    refresh_token: str


# User Response

class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    username: str
    email: EmailStr
    is_active: bool
    is_verified: bool
    created_at: datetime


# Authentication Response

class AuthResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: Literal["bearer"] = "bearer"
    user: UserResponse


# Refresh Token Response

class RefreshTokenResponse(BaseModel):
    access_token: str
    token_type: Literal["bearer"] = "bearer"