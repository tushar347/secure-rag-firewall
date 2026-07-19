from __future__ import annotations

import base64
from fastapi import APIRouter, File, Form, UploadFile
from app.schemas.base import ResponseEnvelope
from app.services.ocr_service import ocr_service

router = APIRouter(prefix="/ocr", tags=["ocr"])


@router.post("", response_model=ResponseEnvelope[dict], include_in_schema=False)
async def run_ocr(file: UploadFile = File(...), language: str | None = Form(default=None)) -> ResponseEnvelope[dict]:
    content = await file.read()
    result = ocr_service.extract_text(content, file.filename or "upload")
    return ResponseEnvelope(
        success=result.get("status") == "ok",
        data={
            "filename": file.filename,
            "language": language or result.get("language", "mixed"),
            "engine": result.get("engine", "unknown"),
            "text": result.get("text", ""),
            "message": result.get("message", "OCR completed."),
        },
        message="OCR processing completed.",
    )
