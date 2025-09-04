import json
import asyncio
from typing import Any, Optional, Dict
from datetime import datetime, timedelta
from ..core.config import settings
from ..domain.repositories import CacheRepository

class InMemoryCache(CacheRepository):
    def __init__(self):
        self._cache: Dict[str, Dict[str, Any]] = {}
        self._lock = asyncio.Lock()
    
    async def get(self, key: str) -> Optional[Any]:
        async with self._lock:
            if key in self._cache:
                entry = self._cache[key]
                if entry["expires_at"] > datetime.utcnow():
                    return entry["value"]
                else:
                    del self._cache[key]
            return None
    
    async def set(self, key: str, value: Any, ttl: Optional[int] = None) -> bool:
        if ttl is None:
            ttl = settings.CACHE_TTL
        
        expires_at = datetime.utcnow() + timedelta(seconds=ttl)
        
        async with self._lock:
            self._cache[key] = {
                "value": value,
                "expires_at": expires_at
            }
        return True
    
    async def delete(self, key: str) -> bool:
        async with self._lock:
            if key in self._cache:
                del self._cache[key]
                return True
            return False
    
    async def exists(self, key: str) -> bool:
        return await self.get(key) is not None
    
    async def clear_expired(self):
        async with self._lock:
            now = datetime.utcnow()
            expired_keys = [
                key for key, entry in self._cache.items()
                if entry["expires_at"] <= now
            ]
            for key in expired_keys:
                del self._cache[key]

class CacheManager:
    def __init__(self):
        self.cache: Optional[CacheRepository] = None
        self._cleanup_task: Optional[asyncio.Task] = None
    
    async def initialize(self):

        self.cache = InMemoryCache()

        if isinstance(self.cache, InMemoryCache):
            self._cleanup_task = asyncio.create_task(self._cleanup_loop())
    
    async def _cleanup_loop(self):

        while True:
            try:
                await asyncio.sleep(300)
                if isinstance(self.cache, InMemoryCache):
                    await self.cache.clear_expired()
            except asyncio.CancelledError:
                break
            except Exception as e:
                print(f"Cache cleanup error: {e}")
    
    async def close(self):
        if self._cleanup_task:
            self._cleanup_task.cancel()
            try:
                await self._cleanup_task
            except asyncio.CancelledError:
                pass
    
    def get_cache(self) -> CacheRepository:
        if self.cache is None:
            raise RuntimeError("Cache not initialized")
        return self.cache

cache_manager = CacheManager()