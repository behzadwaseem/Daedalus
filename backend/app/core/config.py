from pydantic_settings import BaseSettings
from pydantic import Field, computed_field
from functools import lru_cache
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]  # Daedalus/

class Settings(BaseSettings):
    
    # App
    app_name: str = "Daedalus"
    environment: str = "local"
    
    # Database components
    db_host: str
    db_port: int = 5432
    db_name: str
    db_user: str
    db_password: str


    # Database
    @computed_field
    @property
    def database_url(self) -> str:
        return (
            f"postgresql+psycopg2://{self.db_user}:"
            f"{self.db_password}@"
            f"{self.db_host}:"
            f"{self.db_port}/"
            f"{self.db_name}"
        )

    # Embeddings
    embedding_model_name: str = "sentence-transformers/all-MiniLM-L6-v2"
    embedding_dim: int = 384

    # Retrieval
    top_k_sections: int = 5

    # LLM (future)
    llm_provider: str | None = None
    llm_model_name: str | None = None
    llm_api_key: str | None = None


    class Config:
        env_file = BASE_DIR / ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    """
    Cached settings object so config is loaded once per process.
    """
    return Settings()
