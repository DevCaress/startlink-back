from ..application.services import spacex_service

async def get_spacex_service():
    """Dependency to get SpaceX service instance"""
    return spacex_service