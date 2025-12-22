from sentence_transformers import SentenceTransformer
from typing import List

from app.core.config import get_settings

_model = None # make global to cache model

def get_embedding_model() -> SentenceTransformer:
    # instantiate new model if no model has been created yet
    global _model
    if _model is None:
        _model = SentenceTransformer(get_settings().embedding_model_name)
    return _model

def embed_text(text: str) -> List[float]:
    model = get_embedding_model()
    embeddings = model.encode(text, normalize_embeddings=True)
    return embeddings.tolist()