from pydantic import BaseModel
from uuid import UUID
from typing import Any, Dict


class TableEvidence(BaseModel):
    """
    Table metdata for tables in the paper.
    """
    id: UUID
    caption: str
    data: Dict[str, Any]
    page: int
