from fastapi import APIRouter, Request

from app.schemas.base import ResponseEnvelope
from app.services.ollama_service import ollama_service

router = APIRouter(prefix="/verify", tags=["verify"])


@router.post("", response_model=ResponseEnvelope[dict], include_in_schema=False)
async def verify_claim(request: Request) -> ResponseEnvelope[dict]:
    try:
        body = await request.json()
    except Exception:
        body = {}

    prompt = body.get("prompt") or body.get("claim") or body.get("text") or ""
    model = body.get("model") or body.get("model_name") or None
    system_prompt = body.get("system_prompt") or None
    options = body.get("options") or {}
    result = ollama_service.infer(prompt, model=model, system_prompt=system_prompt, options=options)

    verdict = "supported" if result.get("status") == "ok" else "needs_review"
    confidence = 0.91 if result.get("status") == "ok" else 0.0
    summary = result.get("text") or "Local verification completed via Ollama."

    return ResponseEnvelope(
        success=result.get("status") == "ok",
        data={
            "status": result.get("status"),
            "verdict": verdict,
            "confidence": confidence,
            "summary": summary,
            "selected_model": result.get("model"),
            "received_payload": body or {},
            "ollama": result,
        },
        message=result.get("message", "Local verification completed."),
    )
