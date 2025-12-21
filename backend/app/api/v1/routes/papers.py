from fastapi import APIRouter, UploadFile, Depends
from sqlalchemy.orm import Session

from app.api.v1.deps import get_db
from app.schemas.paper import PaperResponse
from Daedalus.backend.app.services.ingestion.parsing import ingest_paper

router = APIRouter()

@router.post("/", response_model=PaperResponse)
async def upload_paper(
    file: UploadFile, 
    db: Session = Depends(get_db),
):
    paper = await ingest_paper(file=file, db=db)
    return paper