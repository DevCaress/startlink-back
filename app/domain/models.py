from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum

class LaunchStatus(str, Enum):
    SUCCESS = "success"
    FAILURE = "failure"
    UPCOMING = "upcoming"
    UNKNOWN = "unknown"

class RocketModel(BaseModel):
    id: str
    name: str
    type: str
    active: bool
    stages: int
    boosters: int
    cost_per_launch: Optional[int] = None
    success_rate_pct: Optional[float] = None
    first_flight: Optional[str] = None
    country: str
    company: str
    height: Optional[Dict[str, float]] = None
    diameter: Optional[Dict[str, float]] = None
    mass: Optional[Dict[str, int]] = None
    description: str
    wikipedia: Optional[str] = None
    flickr_images: List[str] = []

class LaunchModel(BaseModel):
    id: str
    name: str
    date_utc: Optional[datetime] = None
    date_unix: Optional[int] = None
    rocket: Optional[str] = None
    rocket_name: Optional[str] = None
    success: Optional[bool] = None
    upcoming: bool
    details: Optional[str] = None
    flight_number: int
    crew: List[str] = []
    payloads: List[str] = []
    launchpad: Optional[str] = None
    cores: List[Dict[str, Any]] = []
    links: Optional[Dict[str, Any]] = None
    auto_update: bool = True
    tbd: bool = False
    hold: bool = False
    net: bool = False

class StarlinkModel(BaseModel):
    id: str
    version: Optional[str] = None
    launch: Optional[str] = None
    longitude: Optional[float] = None
    latitude: Optional[float] = None
    height_km: Optional[float] = None
    velocity_kms: Optional[float] = None
    spacetrack: Optional[Dict[str, Any]] = None

class DashboardStats(BaseModel):
    total_rockets: int
    active_rockets: int
    total_launches: int
    successful_launches: int
    upcoming_launches: int
    total_starlink_satellites: int
    success_rate: float
    latest_launch: Optional[LaunchModel] = None
    next_launch: Optional[LaunchModel] = None

class ApiResponse(BaseModel):
    success: bool = True
    data: Any
    message: Optional[str] = None
    total: Optional[int] = None
    page: Optional[int] = None
    per_page: Optional[int] = None

class ErrorResponse(BaseModel):
    success: bool = False
    error: str
    message: str
    status_code: int