from fastapi import APIRouter
from .endpoints import dashboard, rockets, launches, starlink

api_router = APIRouter()

api_router.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
api_router.include_router(rockets.router, prefix="/rockets", tags=["rockets"])
api_router.include_router(launches.router, prefix="/launches", tags=["launches"])
api_router.include_router(starlink.router, prefix="/starlink", tags=["starlink"])