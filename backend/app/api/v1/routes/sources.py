from fastapi import APIRouter
from app.schemas.base import ResponseEnvelope

router = APIRouter(prefix="/sources", tags=["sources"])


@router.get("", response_model=ResponseEnvelope[list[dict]])
async def get_sources() -> ResponseEnvelope[list[dict]]:
    return ResponseEnvelope(
        success=True,
        data=[
            {"id": "src-1", "title": "Bangladesh Institute Report", "type": "report"},
            {"id": "src-2", "title": "Official Government Notice", "type": "government"},
        ],
        message="Mock sources response generated.",
    )
