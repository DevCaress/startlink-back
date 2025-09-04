from fastapi import APIRouter, HTTPException, Query, Path, Depends
from typing import List, Optional, Dict, Any

from ...application.services import spacex_service
from ...domain.models import ApiResponse, LaunchModel
from ..dependencies import get_spacex_service

router = APIRouter()

@router.get("/", response_model=ApiResponse)
async def get_launches(
    limit: Optional[int] = Query(None, ge=1, le=100, description="Number of launches to return (max 100)"),
    offset: Optional[int] = Query(None, ge=0, description="Number of launches to skip for pagination"),
    success_only: Optional[bool] = Query(None, description="Filter by successful launches only"),
    upcoming_only: Optional[bool] = Query(None, description="Filter by upcoming launches only"),
    sort_by: Optional[str] = Query(None, regex="^(date|name|flight_number)$", description="Sort by: date, name, or flight_number"),
    sort_order: str = Query("desc", regex="^(asc|desc)$", description="Sort order: asc or desc"),
    service = Depends(get_spacex_service)
) -> Dict[str, Any]:

    try:
        launches = await service.get_launches(
            limit=limit,
            offset=offset,
            success_only=success_only,
            upcoming_only=upcoming_only,
            sort_by=sort_by,
            sort_order=sort_order
        )
        
        return ApiResponse(
            success=True,
            data=launches,
            total=len(launches),
            page=offset // limit + 1 if limit and offset is not None else None,
            per_page=limit,
            message="Launches retrieved successfully"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve launches: {str(e)}"
        )

@router.get("/{launch_id}", response_model=ApiResponse)
async def get_launch_by_id(
    launch_id: str = Path(..., description="The ID of the launch to retrieve"),
    service = Depends(get_spacex_service)
) -> Dict[str, Any]:
    """
    Get detailed information about a specific launch by ID.
    
    Path Parameters:
        - launch_id: Unique identifier for the launch
    
    Returns:
        Detailed launch information including mission data, rocket details, and payload info.
    """
    try:
        launch = await service.get_launch_by_id(launch_id)
        if not launch:
            raise HTTPException(
                status_code=404,
                detail=f"Launch with ID '{launch_id}' not found"
            )
        
        return ApiResponse(
            success=True,
            data=launch,
            message="Launch retrieved successfully"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to retrieve launch: {str(e)}"
        )