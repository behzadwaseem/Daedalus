from pydantic import BaseModel
from typing import Optional, List

from app.schemas.evidence import EvidenceRef


class AnswerResponse(BaseModel):
    """
    Response returned by the question-answering pipeline.

    The answer is optional to explicitly support refusals.
    Evidence references indicate which sources were used.
    """
    answer: Optional[str]
    refused: bool
    evidence: List[EvidenceRef]