import os
from uuid import UUID
from sqlalchemy.orm import Session
from fastapi import UploadFile

from app.services.ingestion.parsing import parse_pdf
from app.services.ingestion.ingestion_utils import save_temp_file
from app.models.paper import Paper
from app.models.section import Section


def ingest_paper(
        *,
        file: UploadFile,
        chat_id: UUID,
        db: Session,
    ) -> Paper:
    path = save_temp_file(file)

    try:
        parsed = parse_pdf(path)

        paper = Paper(
            chat_id=chat_id,
            filename=file.filename,
            title=file.filename,
        )
        db.add(paper)
        db.flush()  # ensures paper.id is available before section created

        section = Section(
            paper_id=paper.id,
            content=parsed.full_text,
        )
        db.add(section)

        db.commit()
        db.refresh(paper)
        return paper

    finally:
        os.remove(path)