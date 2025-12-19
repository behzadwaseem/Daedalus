from pydantic import BaseModel
from uuid import UUID


class QuestionRequest(BaseModel):
    paper_id: UUID
    question: str