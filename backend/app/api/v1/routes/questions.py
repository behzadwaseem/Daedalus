from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.v1.deps import get_db
from app.schemas.question import QuestionRequest
from app.schemas.answer import AnswerResponse
from app.services.llm.answer import answer_question

router = APIRouter()

@router.post("/", response_model=AnswerResponse)
def ask_question(
    payload: QuestionRequest,
    db: Session = Depends(get_db),
):
    return answer_question(
        chat_id=payload.chat_id,
        paper_id=payload.paper_id,
        question=payload.question,
        db=db,
    )