from pydantic import BaseModel
from uuid import UUID


class SectionEvidence(BaseModel):
    """
    Image metdata for a section in the paper.
    """
    id: UUID
    section_type: str
    content: str
    page_start: int
    page_end: int
