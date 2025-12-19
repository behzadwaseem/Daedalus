from pydantic import BaseModel
from typing import Literal, Union, List, Optional
from uuid import UUID

from app.schemas.section import SectionEvidence
from app.schemas.table import TableEvidence
from app.schemas.figure import FigureEvidence


# FOR USE ONCE END-TO-END PROTOTYPE IS WORKING:
# class Evidence(BaseModel):
#     type: Literal["section", "table", "figure"]
#     source: Union[
#         SectionEvidence,
#         TableEvidence,
#         FigureEvidence,
#     ]

class EvidenceRef(BaseModel):
    type: str           # "section" | "table" | "figure"
    id: UUID


class AnswerResponse(BaseModel):
    answer: Optional[str]
    refused: bool
    evidence: List[EvidenceRef]