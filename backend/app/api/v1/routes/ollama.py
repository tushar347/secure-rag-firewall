from fastapi import APIRouter, Request

from app.schemas.base import ResponseEnvelope
from app.services.ollama_service import ollama_service

router = APIRouter(prefix="/ollama", tags=["ollama"])


@router.get("", response_model=ResponseEnvelope[dict], include_in_schema=False)
async def list_ollama_models() -> ResponseEnvelope[dict]:
    return ResponseEnvelope(success=True, data=ollama_service.list_models(), message="Local Ollama model status retrieved.")


@router.post("/infer", response_model=ResponseEnvelope[dict], include_in_schema=False)
async def infer_with_ollama(request: Request) -> ResponseEnvelope[dict]:
    try:
        payload = await request.json()
    except Exception:
        payload = {}

    prompt = payload.get("prompt") or ""
    model = payload.get("model")
    system_prompt = payload.get("system_prompt")
    options = payload.get("options") or {}
    result = ollama_service.infer(prompt, model=model, system_prompt=system_prompt, options=options)
    return ResponseEnvelope(success=result.get("status") == "ok", data=result, message=result.get("message", "Inference completed."))
