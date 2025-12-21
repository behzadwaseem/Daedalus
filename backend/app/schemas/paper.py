from pydantic import BaseModel
from uuid import UUID
from datetime import datetime


class PaperResponse(BaseModel):
    """
    Response returned by the ingestion pipeline when a PDF is uploaded
    by the user.
    """
    id: UUID
    chat_id: UUID
    title: str
    filename: str
    status: str
    created_at: datetime
