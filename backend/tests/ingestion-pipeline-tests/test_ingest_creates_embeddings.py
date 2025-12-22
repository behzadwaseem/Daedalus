from pathlib import Path
from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.models.chat import Chat
from app.models.section import Section
from app.models.section_embedding import SectionEmbedding
from app.services.ingestion.ingestion import ingest_paper


def test_embeddings_created_after_ingestion():
    print("TEST SCRIPT STARTED")

    db: Session = SessionLocal()

    try:
        # 1. Create test chat
        chat = Chat(title="Embedding Test Chat")
        db.add(chat)
        db.commit()
        db.refresh(chat)

        # 2. Load sample PDF
        base_dir = Path(__file__).resolve().parents[3]
        pdf_path = base_dir / "backend" / "data" / "sample-paper.pdf"

        with open(pdf_path, "rb") as f:
            upload = UploadFile(
                filename="sample.pdf",
                file=f,
            )

            paper = ingest_paper(
                file=upload,
                chat_id=chat.id,
                db=db,
            )

        # 3. Fetch sections
        sections = (
            db.query(Section)
            .filter(Section.paper_id == paper.id)
            .all()
        )

        assert len(sections) > 0, "No sections were created"

        section_ids = [s.id for s in sections]

        # 4. Fetch embeddings
        embeddings = (
            db.query(SectionEmbedding)
            .filter(SectionEmbedding.section_id.in_(section_ids))
            .all()
        )
        print(f"Embeddings: {len(embeddings)} | Sections: {len(sections)}")

        assert len(embeddings) == len(sections), (
            "Number of embeddings does not match number of sections"
        )

        # 5. Validate embedding shape
        for emb in embeddings:
            assert emb.embedding is not None
            assert len(emb.embedding) == 384

        print("Embedding creation test passed")

    finally:
        db.close()

if __name__ == "__main__":
    test_embeddings_created_after_ingestion()