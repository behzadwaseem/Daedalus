from fastapi import APIRouter
from app.api.v1.routes import health, papers, questions

router = APIRouter()

router.include_router(health.router, tags=["health"])
router.include_router(papers.router, prefix="/papers", tags=["papers"])
router.include_router(questions.router, prefix="/questions", tags=["questions"])