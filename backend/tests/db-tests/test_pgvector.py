from sqlalchemy import text
from app.db.session import SessionLocal

db = SessionLocal()

try:
    db.execute(
        text("SELECT '[1,2,3]'::vector")
    )
    print("pgvector working")
finally:
    db.close()