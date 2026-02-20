# schemas/auth.py
from pydantic import BaseModel, EmailStr, Field

class UserLogin(BaseModel):
    email: EmailStr = Field(..., description="The vendor's registered email")
    password: str = Field(..., min_length=6)

class TokenResponse(BaseModel):
    access_token: str
    vendor_id: str
    message: str