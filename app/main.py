from fastapi import FastAPI
from app.core.config import settings
from app.routes import document
app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION)
app.include_router(document.router)


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION
    }
print("How are you ")
