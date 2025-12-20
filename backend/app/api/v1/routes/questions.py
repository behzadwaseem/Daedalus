from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.v1.deps import get_db
from app.schemas.question import QuestionRequest
from app.schemas.answer import AnswerResponse
from app.services.llm.answer import answer_question

router = APIRouter()

@router.post("/", response_model=AnswerResponse)
async def ask_question(
    request: QuestionRequest,
    db: Session = Depends(get_db),
):
    return await answer_question(
        paper_id=request.paper_id,
        question=request.question,
        db=db,
    )