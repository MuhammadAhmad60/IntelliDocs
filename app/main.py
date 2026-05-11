from fastapi import FastAPI
from app.core.config import settings
from app.routes import document
from app.db.mongodb import connect_db, close_db

app = FastAPI(title=settings.APP_NAME, version=settings.APP_VERSION)
app.include_router(document.router)

@app.get("/health")
async def health():
    return {
        "status": "ok",
        "app": settings.APP_NAME,
        "version": settings.APP_VERSION
    }
@app.on_event("startup")
async def startup():
    await connect_db()


@app.on_event("shutdown")
async def shutdown():
    await close_db()