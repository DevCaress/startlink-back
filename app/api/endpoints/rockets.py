from fastapi import APIRouter, HTTPException, Query, Path, Depends
from typing import List, Optional, Dict, Any

from ...application.services import spacex_service
from ...domain.models import ApiResponse, RocketModel
from ..dependencies import get_spacex_service

router = APIRouter()

@router.get("/", response_model=ApiResponse)
async def get_rockets(
    active_only: Optional[bool] = Query(None, description="Filter by active rockets only"),
    service = Depends(get_spacex_service)
) -> Dict[str, Any]:

    try:
        rockets = await service.get_rockets(active_only=active_only)
        return ApiResponse(
            success=True,
            data=rockets,
            total=len(rockets),
            message="Rockets retrieved successfully"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve rockets: {str(e)}"
        )

@router.get("/{rocket_id}", response_model=ApiResponse)
async def get_rocket_by_id(
    rocket_id: str = Path(..., description="The ID of the rocket to retrieve"),
    service = Depends(get_spacex_service)
) -> Dict[str, Any]:

    try:
        rocket = await service.get_rocket_by_id(rocket_id)
        if not rocket:
            raise HTTPException(
                status_code=404,
                detail=f"Rocket with ID '{rocket_id}' not found"
            )
        
        return ApiResponse(
            success=True,
            data=rocket,
            message="Rocket retrieved successfully"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve rocket: {str(e)}"
        )