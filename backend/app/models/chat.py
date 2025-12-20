# backend/app/models/chat.py
import uuid
from sqlalchemy import Column, Text, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func

from app.db.base import Base


class Chat(Base):
    """
    Represents workspace that groups a single uploaded paper and 
    its associated questions (chat).

    Chats are UI-level containers (similar to ChatGPT conversations)
    and do not imply conversational memory for the LLM.
    """
    __tablename__ = "chats"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())