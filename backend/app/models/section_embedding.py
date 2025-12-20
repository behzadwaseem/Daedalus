from sqlalchemy import Column, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from pgvector.sqlalchemy import Vector

from app.db.base import Base


class SectionEmbedding(Base):
    """
    Stores the embeddings of an individual section of a paper.
    """
    __tablename__ = "section_embeddings"

    section_id = Column(
        UUID(as_uuid=True),
        ForeignKey("sections.id", ondelete="CASCADE"),
        primary_key=True,
    )
    embedding = Column(Vector(1536), nullable=False)