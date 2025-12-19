from pydantic import BaseModel
from uuid import UUID


class SectionEvidence(BaseModel):
    id: UUID
    section_type: str
    content: str
    page_start: int
    page_end: int
