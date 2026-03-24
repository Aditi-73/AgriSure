from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles

from app.models.db_models import Base
from app.routes import auth, chatbot, crop, disease, farmer, history, marketplace, soil, weather
from app.services.ml_service import model_registry
from app.utils.config import settings
from app.utils.database import engine

app = FastAPI(title=settings.app_name, version="1.0.0")
uploads_path = Path("uploads")
uploads_path.mkdir(parents=True, exist_ok=True)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin, "http://localhost:3000", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup_event() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    model_registry.load_models()


app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(farmer.router, prefix="/api/farmer", tags=["farmer"])
app.include_router(crop.router, prefix="/api/crop", tags=["crop"])
app.include_router(disease.router, prefix="/api/disease", tags=["disease"])
app.include_router(soil.router, prefix="/api/soil", tags=["soil"])
app.include_router(weather.router, prefix="/api/weather", tags=["weather"])
app.include_router(marketplace.router, prefix="/api/marketplace", tags=["marketplace"])
app.include_router(chatbot.router, prefix="/api/chatbot", tags=["chatbot"])
app.include_router(history.router, prefix="/api", tags=["history"])
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")


@app.exception_handler(HTTPException)
async def http_exception_handler(_: Request, exc: HTTPException) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        content={"status": "error", "data": None, "message": str(exc.detail)},
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(_: Request, exc: RequestValidationError) -> JSONResponse:
    return JSONResponse(
        status_code=422,
        content={"status": "error", "data": {"errors": exc.errors()}, "message": "Validation failed"},
    )


@app.exception_handler(Exception)
async def generic_exception_handler(_: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(
        status_code=500,
        content={"status": "error", "data": None, "message": f"Internal server error: {exc}"},
    )


@app.get("/")
async def health() -> dict:
    return {"status": "success", "data": {"service": "AGRISURE API"}, "message": "API is running"}
