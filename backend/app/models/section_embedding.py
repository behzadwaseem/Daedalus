import uuid
from sqlalchemy import Column, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from pgvector.sqlalchemy import Vector

from app.db.base import Base
from app.core.config import get_settings


class SectionEmbedding(Base):
    """
    Stores the embeddings of an individual section of a paper.
    """
    __tablename__ = "section_embeddings"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    section_id = Column(
        UUID(as_uuid=True),
        ForeignKey("sections.id", ondelete="CASCADE"),
        primary_key=True,
    )
    embedding = Column(Vector(get_settings().embedding_dim), nullable=False)