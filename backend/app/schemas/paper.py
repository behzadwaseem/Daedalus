from pydantic import BaseModel
from uuid import UUID
from datetime import datetime


class PaperResponse(BaseModel):
    id: UUID
    title: str
    filename: str
    status: str
    created_at: datetime