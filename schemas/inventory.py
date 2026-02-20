from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime

class InventoryUpdate(BaseModel):
    quantity: int = Field(..., ge=0)

class InventoryResponse(BaseModel):
    id: UUID
    product_id: UUID
    quantity: int
    last_updated: datetime