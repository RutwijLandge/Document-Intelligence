from fastapi import FastAPI

from app.config import settings


app = FastAPI(
    title=settings.APP_NAME,
    description="Multimodal Document Intelligence and AI Research Assistant",
    version="1.0.0"
)


@app.get("/")
async def root():

    return {
        "message": "Document Intelligence API is running",
        "application": settings.APP_NAME,
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():

    return {
        "status": "healthy",
        "llm_configured": bool(settings.GROQ_API_KEY),
        "model": settings.GROQ_MODEL
    }