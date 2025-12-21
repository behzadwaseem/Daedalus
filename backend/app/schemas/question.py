from pydantic import BaseModel
from uuid import UUID


class QuestionRequest(BaseModel):
    """
    Request sent when the user asks questions about a specific paper.
    """
    chat_id: UUID
    paper_id: UUID
    question: str