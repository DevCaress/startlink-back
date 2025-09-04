from fastapi import APIRouter, HTTPException, Query, Depends
from typing import List, Optional, Dict, Any

from ...application.services import spacex_service
from ...domain.models import ApiResponse, StarlinkModel
from ..dependencies import get_spacex_service

router = APIRouter()

@router.get("/", response_model=ApiResponse)
async def get_starlink_satellites(
    limit: Optional[int] = Query(None, ge=1, le=100, description="Number of satellites to return (max 100)"),
    offset: Optional[int] = Query(None, ge=0, description="Number of satellites to skip for pagination"),
    service = Depends(get_spacex_service)
) -> Dict[str, Any]:

    try:
        satellites = await service.get_starlink_satellites(
            limit=limit,
            offset=offset
        )
        
        return ApiResponse(
            success=True,
            data=satellites,
            total=len(satellites),
            page=offset // limit + 1 if limit and offset is not None else None,
            per_page=limit,
            message="Starlink satellites retrieved successfully"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve Starlink satellites: {str(e)}"
        )