from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID
from datetime import datetime

class ProductBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=150)
    description: Optional[str] = None
    category: Optional[str] = None
    base_price: float = Field(..., gt=0) 

class ProductCreate(ProductBase):
    vendor_id: UUID 

class ProductResponse(ProductBase):
    id: UUID
    vendor_id: UUID
    created_at: datetime