from fastapi import APIRouter, Depends

from app.core.config import Settings, get_settings
from app.dependencies import get_request_context
from app.schemas.base import ResponseEnvelope

router = APIRouter(prefix="/health", tags=["health"])


@router.get("", response_model=ResponseEnvelope[dict], include_in_schema=False)
async def health_check(
    settings: Settings = Depends(get_settings),
    request_context: dict = Depends(get_request_context),
):
    return ResponseEnvelope(
        success=True,
        data={
            "status": "ok",
            "service": settings.app_name,
            "environment": settings.environment,
            "request": request_context,
        },
        message="Backend foundation is healthy.",
    )
