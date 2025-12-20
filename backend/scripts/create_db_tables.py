from app.db.session import engine
from app.db.base import Base

# import models so sqlalchemy knows about them
import app.models  # noqa: F401

def main():
    try:
        Base.metadata.create_all(bind=engine)
        print("Tables created successfully.")
    except Exception as e:
        print("Error creating db tables: {e}")

if __name__ == "__main__":
    main()