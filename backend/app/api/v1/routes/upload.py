from fastapi import APIRouter, Request
from app.schemas.base import ResponseEnvelope

router = APIRouter(prefix="/upload", tags=["upload"])


@router.post("", response_model=ResponseEnvelope[dict], include_in_schema=False)
async def upload_document(request: Request) -> ResponseEnvelope[dict]:
    try:
        body = await request.json()
    except Exception:
        body = {}
    return ResponseEnvelope(
        success=True,
        data={
            "status": "uploaded",
            "file_id": "mock-file-001",
            "filename": body.get("filename") if isinstance(body, dict) else None,
            "message": "Mock upload accepted.",
        },
        message="Mock upload response generated.",
    )
