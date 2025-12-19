from pydantic import BaseModel
from uuid import UUID

# for eventual multi-modal model support
class FigureEvidence(BaseModel):
    id: UUID
    caption: str
    image_url: str
    page: int