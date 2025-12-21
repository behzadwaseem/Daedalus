from uuid import uuid4
from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.models.chat import Chat
from app.services.ingestion.ingestion import ingest_paper

if __name__ == "__main__":
    db: Session = SessionLocal()

    try:
        # create test chat to satisfy chat FK constraints for papers
        chat = Chat(title="Test Chat")
        db.add(chat)
        db.commit()
        db.refresh(chat)

        with open("backend/data/sample-paper.pdf", "rb") as f:
            upload = UploadFile(
                filename="sample.pdf",
                file=f,
            )

            paper = ingest_paper(
                file=upload,
                chat_id=chat.id,  # use newly created test chat's id
                db=db,
            )

            print("Paper created:", paper.id)

    finally:
        db.close()
