from fastapi import APIRouter, HTTPException, Depends
from typing import Dict, Any

from ...application.services import spacex_service
from ...domain.models import ApiResponse, ErrorResponse, DashboardStats
from ..dependencies import get_spacex_service

router = APIRouter()

@router.get("/", response_model=ApiResponse)
async def get_dashboard_stats(
    service = Depends(get_spacex_service)
) -> Dict[str, Any]:

    try:
        stats = await service.get_dashboard_stats()
        return ApiResponse(
            success=True,
            data=stats,
            message="Dashboard statistics retrieved successfully"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve dashboard statistics: {str(e)}"
        )