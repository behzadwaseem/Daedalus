import uuid
from sqlalchemy import Column, Text, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.db.base import Base

class Paper(Base):
    """
    Stores metadata and filepaths for PDFs of papers uploaded by the user.
    """
    __tablename__ = "papers"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    chat_id = Column(
        UUID(as_uuid=True),
        ForeignKey("chats.id", ondelete="CASCADE"),
        nullable=False,
    )
    title = Column(Text)
    filename = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())