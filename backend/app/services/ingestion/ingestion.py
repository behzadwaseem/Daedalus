import os
from uuid import UUID
from sqlalchemy.orm import Session
from fastapi import UploadFile

from app.services.ingestion.parsing import parse_pdf
from app.services.ingestion.ingestion_utils import save_temp_file
from app.models.paper import Paper
from app.models.section import Section
from app.workers.embed_sections import embed_sections_for_paper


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
        db.flush()  # ensures paper.id is available

        # NOTE: currently storing full text as a single section.
        # This will be split into multiple sections later for retrieval.
        section = Section(
            paper_id=paper.id,
            content=parsed.full_text,
        )
        db.add(section)
        db.flush()
        print("Running embed_sections_for_paper for paper", paper.id)

        embed_sections_for_paper(
            paper_id=paper.id,
            db=db,
        )

        db.commit()
        db.refresh(paper)

        return paper

    finally:
        if os.path.exists(path):
            os.remove(path)