from pydantic import BaseModel, Field
from typing import Optional, Literal, Union
from enum import Enum

class ActionType(str, Enum):
    CREATE = "CREATE"
    READ = "READ"
    UPDATE = "UPDATE"
    DELETE = "DELETE"
    ANALYZE = "ANALYZE"

class ResourceType(str, Enum):
    PRODUCT = "PRODUCT"
    INVENTORY = "INVENTORY"
    ORDER = "ORDER"

class ProductPayload(BaseModel):
    name: str = Field(description="The name of the product")
    quantity: Optional[int] = Field(None, description="The amount of inventory")
    price: Optional[float] = Field(None, description="The price per unit")
    category: Optional[str] = Field(None, description="Product category")

class AnalyticsPayload(BaseModel):
    metric: Literal["sales_count", "total_revenue", "inventory_level"]
    timeframe: Literal["today", "this_week", "this_month", "all_time"] = "all_time"
    target_item: Optional[str] = None

class AgentCommand(BaseModel):
    action: ActionType
    resource: ResourceType
    payload: Union[ProductPayload, AnalyticsPayload] = Field(
        description="The extracted data for the action."
    )
    confidence_score: float = Field(ge=0.0, le=1.0)