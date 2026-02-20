from pydantic import BaseModel, Field
from typing import Optional

# 1. The Base: Properties shared across all models
class TaskBase(BaseModel):
    # The '...' means it's required. We force a min and max length.
    title: str = Field(..., min_length=3, max_length=100)
    description: Optional[str] = None
    is_completed: bool = False

# 2. Input for POST: Same as base, but keeps names distinct
class TaskCreate(TaskBase):
    pass

# 3. Input for PUT: Everything is optional so users can update just one field
class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=3, max_length=100)
    description: Optional[str] = None
    is_completed: Optional[bool] = None

# 4. Output for GET/Responses: Adds the database-generated fields
class TaskResponse(TaskBase):
    id: int
    created_at: str