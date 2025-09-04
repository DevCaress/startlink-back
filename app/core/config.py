from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = True
    
    SPACEX_API_BASE_URL: str = "https://api.spacexdata.com/v4"
    SPACEX_API_TIMEOUT: int = 30
    
    CACHE_TTL: int = 3600 
    REDIS_URL: Optional[str] = None 
    
    RATE_LIMIT_REQUESTS: int = 100
    RATE_LIMIT_WINDOW: int = 60 
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()