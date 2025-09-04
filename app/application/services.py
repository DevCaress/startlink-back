import json
from typing import List, Optional, Dict, Any
from ..domain.models import RocketModel, LaunchModel, StarlinkModel, DashboardStats
from ..domain.repositories import SpaceXRepository, CacheRepository
from ..infrastructure.spacex_client import SpaceXAPIClient
from ..infrastructure.cache import cache_manager

class SpaceXService:
    def __init__(self):
        self.spacex_client: SpaceXRepository = SpaceXAPIClient()
        self.cache: Optional[CacheRepository] = None
    
    async def _get_cache(self) -> CacheRepository:
        if self.cache is None:
            self.cache = cache_manager.get_cache()
        return self.cache
    
    async def _get_cached_or_fetch(self, cache_key: str, fetch_func, *args, **kwargs):

        cache = await self._get_cache()
        
        cached_data = await cache.get(cache_key)
        if cached_data is not None:
            return cached_data
        
        data = await fetch_func(*args, **kwargs)
        
        await cache.set(cache_key, data)
        
        return data
    
    async def get_rockets(self, active_only: Optional[bool] = None) -> List[RocketModel]:
        cache_key = f"rockets:active_{active_only}"
        
        rockets = await self._get_cached_or_fetch(
            cache_key,
            self.spacex_client.get_rockets
        )
        
        if active_only is not None:
            rockets = [rocket for rocket in rockets if rocket.active == active_only]
        
        return rockets
    
    async def get_rocket_by_id(self, rocket_id: str) -> Optional[RocketModel]:
        cache_key = f"rocket:{rocket_id}"
        
        return await self._get_cached_or_fetch(
            cache_key,
            self.spacex_client.get_rocket_by_id,
            rocket_id
        )
    
    async def get_launches(
        self,
        limit: Optional[int] = None,
        offset: Optional[int] = None,
        success_only: Optional[bool] = None,
        upcoming_only: Optional[bool] = None,
        sort_by: Optional[str] = None,
        sort_order: str = "desc"
    ) -> List[LaunchModel]:
        cache_key = f"launches:limit_{limit}:offset_{offset}:success_{success_only}:upcoming_{upcoming_only}"
        
        launches = await self._get_cached_or_fetch(
            cache_key,
            self.spacex_client.get_launches,
            limit,
            offset
        )
        
        if success_only is not None:
            launches = [launch for launch in launches if launch.success == success_only]
        
        if upcoming_only is not None:
            launches = [launch for launch in launches if launch.upcoming == upcoming_only]
        
        if sort_by:
            reverse = sort_order.lower() == "desc"
            if sort_by == "date":
                launches.sort(key=lambda x: x.date_utc or datetime.min, reverse=reverse)
            elif sort_by == "name":
                launches.sort(key=lambda x: x.name, reverse=reverse)
            elif sort_by == "flight_number":
                launches.sort(key=lambda x: x.flight_number, reverse=reverse)
        
        return launches
    
    async def get_launch_by_id(self, launch_id: str) -> Optional[LaunchModel]:
        cache_key = f"launch:{launch_id}"
        
        return await self._get_cached_or_fetch(
            cache_key,
            self.spacex_client.get_launch_by_id,
            launch_id
        )
    
    async def get_starlink_satellites(
        self,
        limit: Optional[int] = None,
        offset: Optional[int] = None
    ) -> List[StarlinkModel]:
        cache_key = f"starlink:limit_{limit}:offset_{offset}"
        
        return await self._get_cached_or_fetch(
            cache_key,
            self.spacex_client.get_starlink_satellites,
            limit,
            offset
        )
    
    async def get_dashboard_stats(self) -> DashboardStats:
        cache_key = "dashboard:stats"
        
        return await self._get_cached_or_fetch(
            cache_key,
            self.spacex_client.get_dashboard_stats
        )
    
    async def invalidate_cache(self, pattern: Optional[str] = None):
        cache = await self._get_cache()
        pass

spacex_service = SpaceXService()