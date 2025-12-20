import uuid
from sqlalchemy import Column, Text, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID

from app.db.base import Base


class Section(Base):
    """
    Stores raw text extracted from the paper.

    Sections are treated as ground-truth evidence and are never
    modified/summarized by the LLM (this avoids accidentally misrepresenting
    the paper's information and leading to false content communication).
    """
    __tablename__ = "sections"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    paper_id = Column(
        UUID(as_uuid=True),
        ForeignKey("papers.id", ondelete="CASCADE"),
        nullable=False
    )
    content = Column(Text, nullable=False)
    page_start = Column(Integer)
    page_end = Column(Integer)