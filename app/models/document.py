from pydantic import BaseModel, Field
from datetime import datetime, timezone

# What user send us
class DocumentCreate(BaseModel):
    title: str
    content: str


# what we will send back to user
class DocumentResponse(BaseModel):
    id: str
    title: str
    content: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))