from fastapi import APIRouter
from app.schemas.base import ResponseEnvelope

router = APIRouter(prefix="/history", tags=["history"])


@router.get("", response_model=ResponseEnvelope[list[dict]])
async def get_history() -> ResponseEnvelope[list[dict]]:
    return ResponseEnvelope(
        success=True,
        data=[
            {"id": "mock-1", "status": "completed", "summary": "Mock verification history entry"},
            {"id": "mock-2", "status": "pending", "summary": "Awaiting evidence review"},
        ],
        message="Mock history response generated.",
    )
