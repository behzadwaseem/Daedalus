from fastapi import FastAPI

from app.api.v1.router import router as api_v1_router

app = FastAPI(
    title="Daedalus",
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