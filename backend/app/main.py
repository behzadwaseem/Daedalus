from fastapi import FastAPI

from app.api.v1.router import router as api_v1_router
from app.core.config import get_settings

app = FastAPI(
    title=get_settings().app_name,
    version="0.1.0",
)

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}


# Mount versioned API
app.include_router(
    api_v1_router,
    # prefix="/api/v1",
)