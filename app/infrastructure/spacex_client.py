import httpx
from typing import List, Optional, Dict, Any
from datetime import datetime
import asyncio
from ..core.config import settings
from ..domain.models import RocketModel, LaunchModel, StarlinkModel, DashboardStats
from ..domain.repositories import SpaceXRepository

class SpaceXAPIClient(SpaceXRepository):
    def __init__(self):
        self.base_url = settings.SPACEX_API_BASE_URL
        self.timeout = settings.SPACEX_API_TIMEOUT
        self.client = None
    
    async def _get_client(self) -> httpx.AsyncClient:
        if self.client is None:
            self.client = httpx.AsyncClient(
                timeout=httpx.Timeout(self.timeout),
                limits=httpx.Limits(max_keepalive_connections=20, max_connections=100)
            )
        return self.client
    
    async def _make_request(self, endpoint: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        client = await self._get_client()
        url = f"{self.base_url}/{endpoint}"
        
        try:
            response = await client.get(url, params=params or {})
            response.raise_for_status()
            return response.json()
        except httpx.HTTPError as e:
            raise Exception(f"SpaceX API request failed: {str(e)}")
    
    async def get_rockets(self) -> List[RocketModel]:
        data = await self._make_request("rockets")
        rockets = []
        
        for rocket_data in data:
            rocket = RocketModel(
                id=rocket_data.get("id", ""),
                name=rocket_data.get("name", ""),
                type=rocket_data.get("type", ""),
                active=rocket_data.get("active", False),
                stages=rocket_data.get("stages", 0),
                boosters=rocket_data.get("boosters", 0),
                cost_per_launch=rocket_data.get("cost_per_launch"),
                success_rate_pct=rocket_data.get("success_rate_pct"),
                first_flight=rocket_data.get("first_flight"),
                country=rocket_data.get("country", ""),
                company=rocket_data.get("company", ""),
                height=rocket_data.get("height"),
                diameter=rocket_data.get("diameter"),
                mass=rocket_data.get("mass"),
                description=rocket_data.get("description", ""),
                wikipedia=rocket_data.get("wikipedia"),
                flickr_images=rocket_data.get("flickr_images", [])
            )
            rockets.append(rocket)
        
        return rockets
    
    async def get_rocket_by_id(self, rocket_id: str) -> Optional[RocketModel]:
        try:
            data = await self._make_request(f"rockets/{rocket_id}")
            return RocketModel(
                id=data.get("id", ""),
                name=data.get("name", ""),
                type=data.get("type", ""),
                active=data.get("active", False),
                stages=data.get("stages", 0),
                boosters=data.get("boosters", 0),
                cost_per_launch=data.get("cost_per_launch"),
                success_rate_pct=data.get("success_rate_pct"),
                first_flight=data.get("first_flight"),
                country=data.get("country", ""),
                company=data.get("company", ""),
                height=data.get("height"),
                diameter=data.get("diameter"),
                mass=data.get("mass"),
                description=data.get("description", ""),
                wikipedia=data.get("wikipedia"),
                flickr_images=data.get("flickr_images", [])
            )
        except Exception:
            return None
    
    async def get_launches(self, limit: Optional[int] = None, offset: Optional[int] = None) -> List[LaunchModel]:
        params = {}
        if limit:
            params["limit"] = limit
        if offset:
            params["offset"] = offset
            
        data = await self._make_request("launches", params)
        launches = []
        
        for launch_data in data:

            rocket_name = None
            if launch_data.get("rocket"):
                try:
                    rocket_data = await self._make_request(f"rockets/{launch_data['rocket']}")
                    rocket_name = rocket_data.get("name")
                except Exception:
                    pass
            
            launch = LaunchModel(
                id=launch_data.get("id", ""),
                name=launch_data.get("name", ""),
                date_utc=datetime.fromisoformat(launch_data["date_utc"].replace("Z", "+00:00")) if launch_data.get("date_utc") else None,
                date_unix=launch_data.get("date_unix"),
                rocket=launch_data.get("rocket"),
                rocket_name=rocket_name,
                success=launch_data.get("success"),
                upcoming=launch_data.get("upcoming", False),
                details=launch_data.get("details"),
                flight_number=launch_data.get("flight_number", 0),
                crew=launch_data.get("crew", []),
                payloads=launch_data.get("payloads", []),
                launchpad=launch_data.get("launchpad"),
                cores=launch_data.get("cores", []),
                links=launch_data.get("links"),
                auto_update=launch_data.get("auto_update", True),
                tbd=launch_data.get("tbd", False),
                hold=launch_data.get("hold", False),
                net=launch_data.get("net", False)
            )
            launches.append(launch)
        
        return launches
    
    async def get_launch_by_id(self, launch_id: str) -> Optional[LaunchModel]:
        try:
            data = await self._make_request(f"launches/{launch_id}")
            
            rocket_name = None
            if data.get("rocket"):
                try:
                    rocket_data = await self._make_request(f"rockets/{data['rocket']}")
                    rocket_name = rocket_data.get("name")
                except Exception:
                    pass
            
            return LaunchModel(
                id=data.get("id", ""),
                name=data.get("name", ""),
                date_utc=datetime.fromisoformat(data["date_utc"].replace("Z", "+00:00")) if data.get("date_utc") else None,
                date_unix=data.get("date_unix"),
                rocket=data.get("rocket"),
                rocket_name=rocket_name,
                success=data.get("success"),
                upcoming=data.get("upcoming", False),
                details=data.get("details"),
                flight_number=data.get("flight_number", 0),
                crew=data.get("crew", []),
                payloads=data.get("payloads", []),
                launchpad=data.get("launchpad"),
                cores=data.get("cores", []),
                links=data.get("links"),
                auto_update=data.get("auto_update", True),
                tbd=data.get("tbd", False),
                hold=data.get("hold", False),
                net=data.get("net", False)
            )
        except Exception:
            return None
    
    async def get_starlink_satellites(self, limit: Optional[int] = None, offset: Optional[int] = None) -> List[StarlinkModel]:
        params = {}
        if limit:
            params["limit"] = limit
        if offset:
            params["offset"] = offset
            
        data = await self._make_request("starlink", params)
        satellites = []
        
        for sat_data in data:
            satellite = StarlinkModel(
                id=sat_data.get("id", ""),
                version=sat_data.get("version"),
                launch=sat_data.get("launch"),
                longitude=sat_data.get("longitude"),
                latitude=sat_data.get("latitude"),
                height_km=sat_data.get("height_km"),
                velocity_kms=sat_data.get("velocity_kms"),
                spacetrack=sat_data.get("spacetrack")
            )
            satellites.append(satellite)
        
        return satellites
    
    async def get_dashboard_stats(self) -> DashboardStats:

        rockets_task = self.get_rockets()
        launches_task = self.get_launches()
        starlink_task = self.get_starlink_satellites(limit=1)  # Just to get count
        
        rockets, launches, starlink_sample = await asyncio.gather(
            rockets_task, launches_task, starlink_task
        )
        
        total_rockets = len(rockets)
        active_rockets = sum(1 for rocket in rockets if rocket.active)
        
        total_launches = len(launches)
        successful_launches = sum(1 for launch in launches if launch.success is True)
        upcoming_launches = sum(1 for launch in launches if launch.upcoming)
        
        success_rate = (successful_launches / total_launches * 100) if total_launches > 0 else 0
        
        past_launches = [l for l in launches if not l.upcoming and l.date_utc]
        future_launches = [l for l in launches if l.upcoming and l.date_utc]
        
        latest_launch = max(past_launches, key=lambda x: x.date_utc) if past_launches else None
        next_launch = min(future_launches, key=lambda x: x.date_utc) if future_launches else None
        
        total_starlink = len(await self.get_starlink_satellites())
        
        return DashboardStats(
            total_rockets=total_rockets,
            active_rockets=active_rockets,
            total_launches=total_launches,
            successful_launches=successful_launches,
            upcoming_launches=upcoming_launches,
            total_starlink_satellites=total_starlink,
            success_rate=round(success_rate, 2),
            latest_launch=latest_launch,
            next_launch=next_launch
        )
    
    async def close(self):
        if self.client:
            await self.client.aclose()