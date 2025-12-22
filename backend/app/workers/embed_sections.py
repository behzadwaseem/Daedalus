from sqlalchemy.orm import Session

from app.models.section import Section
from app.models.section_embedding import SectionEmbedding
from app.core.embeddings import embed_text


def embed_sections_for_paper(*, paper_id, db: Session) -> None:
    sections = (
        db.query(Section)
        .filter(Section.paper_id == paper_id)
        .all()
    )

    print("Found sections:", len(sections))

    for section in sections:
        print("Embedding section:", section.id)
        embedding = embed_text(section.content)

        section_embedding = SectionEmbedding(
            section_id=section.id,
            embedding=embedding,
        )
        db.add(section_embedding)