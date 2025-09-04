from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import uvicorn

from app.api.routes import api_router
from app.core.config import settings
from app.infrastructure.cache import cache_manager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await cache_manager.initialize()
    yield
    await cache_manager.close()

app = FastAPI(
    title="SpaceX Data API",
    description="A RESTful API that retrieves and processes SpaceX data",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api")

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )