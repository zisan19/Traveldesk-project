from fastapi import FastAPI
from app.core.config import get_settings
from app.core.exceptions.handlers import register_exception_handlers
from app.db.session import engine
from app.modules.auth.controller import router as auth_router
from app.modules.destinations.controller import router as destinations_router
from app.modules.inquiries.controller import router as inquiries_router

settings = get_settings()
app = FastAPI(title=settings.APP_NAME, version="1.0.0")
register_exception_handlers(app)

app.include_router(auth_router, prefix="/api/v1")
app.include_router(destinations_router, prefix="/api/v1")
app.include_router(inquiries_router, prefix="/api/v1")


@app.get("/health", tags=["Health"])
async def health():
    return {"status": "ok", "app": settings.APP_NAME}


@app.on_event("shutdown")
async def shutdown():
    await engine.dispose()
