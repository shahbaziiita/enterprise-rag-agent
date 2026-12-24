from fastapi import FastAPI

from app.api.documents import router as documents_router

app = FastAPI(
    title="Enterprise RAG Agent",
    description="Document-based AI assistant with RAG and agents",
    version="1.0.0",
)

app.include_router(documents_router)


@app.get("/")
def root():
    return {"message": "Enterprise RAG Agent API is running"}
