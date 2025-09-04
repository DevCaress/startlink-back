from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any
from .models import RocketModel, LaunchModel, StarlinkModel, DashboardStats

class SpaceXRepository(ABC):
    @abstractmethod
    async def get_rockets(self) -> List[RocketModel]:
        pass
    
    @abstractmethod
    async def get_rocket_by_id(self, rocket_id: str) -> Optional[RocketModel]:
        pass
    
    @abstractmethod
    async def get_launches(self, limit: Optional[int] = None, offset: Optional[int] = None) -> List[LaunchModel]:
        pass
    
    @abstractmethod
    async def get_launch_by_id(self, launch_id: str) -> Optional[LaunchModel]:
        pass
    
    @abstractmethod
    async def get_starlink_satellites(self, limit: Optional[int] = None, offset: Optional[int] = None) -> List[StarlinkModel]:
        pass
    
    @abstractmethod
    async def get_dashboard_stats(self) -> DashboardStats:
        pass

class CacheRepository(ABC):
    @abstractmethod
    async def get(self, key: str) -> Optional[Any]:
        pass
    
    @abstractmethod
    async def set(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        pass
    
    @abstractmethod
    async def delete(self, key: str) -> bool:
        pass
    
    @abstractmethod
    async def exists(self, key: str) -> bool:
        pass