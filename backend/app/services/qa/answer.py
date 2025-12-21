from uuid import UUID
from sqlalchemy.orm import Session

from app.models.section import Section
from app.models.question_log import QuestionLog
from app.schemas.answer import AnswerResponse
from app.schemas.evidence import EvidenceRef


def answer_question(
    *,
    chat_id: UUID,
    paper_id: UUID,
    question: str,
    db: Session,
) -> AnswerResponse:
    """
    Minimal QA stub.

    Returns a placeholder answer citing the first section
    of the paper as evidence.
    """

    section = (
        db.query(Section)
        .filter(Section.paper_id == paper_id)
        .order_by(Section.id)
        .first()
    )

    if section is None:
        response = AnswerResponse(
            answer=None,
            refused=True,
            evidence=[],
        )
    else:
        response = AnswerResponse(
            answer="This is a placeholder answer based on the paper content.",
            refused=False,
            evidence=[
                EvidenceRef(type="section", id=section.id)
            ],
        )
    
    # log qa pair to db:
    log = QuestionLog(
        chat_id=chat_id,
        paper_id=paper_id,
        question=question,
        answer=response.answer,
        refused=response.refused,
        evidence=[
            {
                "type": e.type,
                "id": str(e.id),
            }
            for e in response.evidence
        ]

    )
    db.add(log)
    db.commit()

    return response