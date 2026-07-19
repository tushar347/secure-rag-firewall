from __future__ import annotations

import io
import os
import tempfile
from pathlib import Path
from typing import Any

from PIL import Image
from pypdf import PdfReader


class OCRService:
    def __init__(self) -> None:
        self._paddle_ocr = None
        self._easyocr = None
        self._engine = None
        self._engine_name = None

    def _init_paddle(self) -> None:
        try:
            from paddleocr import PaddleOCR

            self._paddle_ocr = PaddleOCR(use_angle_cls=True, lang="bn")
            self._engine = self._paddle_ocr
            self._engine_name = "paddleocr"
        except Exception:
            self._engine = None
            self._engine_name = None

    def _init_easyocr(self) -> None:
        try:
            import easyocr

            self._easyocr = easyocr.Reader(["bn", "en"], gpu=False)
            self._engine = self._easyocr
            self._engine_name = "easyocr"
        except Exception:
            self._engine = None
            self._engine_name = None

    def _ensure_engine(self) -> None:
        if self._engine is None:
            self._init_paddle()
        if self._engine is None:
            self._init_easyocr()

    def extract_text_from_image(self, image_bytes: bytes) -> dict[str, Any]:
        self._ensure_engine()
        if self._engine is None:
            return {
                "status": "error",
                "engine": "none",
                "text": "",
                "message": "No OCR engine was available.",
            }

        image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        target = io.BytesIO()
        image.save(target, format="PNG")
        image_bytes = target.getvalue()

        if self._engine_name == "paddleocr":
            results = self._paddle_ocr.ocr(image_bytes, cls=True)
            lines = []
            for page in results or []:
                for line in page or []:
                    if isinstance(line, (list, tuple)) and len(line) >= 1:
                        text = line[1][0] if len(line[1]) > 0 else ""
                        lines.append(text)
            text = "\n".join(lines).strip()
            return {"status": "ok", "engine": "paddleocr", "text": text, "language": "mixed"}

        if self._engine_name == "easyocr":
            results = self._easyocr.readtext(image_bytes, detail=0)
            text = "\n".join(results).strip()
            return {"status": "ok", "engine": "easyocr", "text": text, "language": "mixed"}

        return {"status": "error", "engine": self._engine_name or "unknown", "text": "", "message": "OCR engine failed."}

    def extract_text_from_pdf(self, pdf_bytes: bytes) -> dict[str, Any]:
        try:
            reader = PdfReader(io.BytesIO(pdf_bytes))
            page_texts = []
            for page in reader.pages:
                page_text = page.extract_text() or ""
                page_texts.append(page_text)
            combined = "\n\n".join(page_texts).strip()
            if combined:
                return {"status": "ok", "engine": "pdf-text", "text": combined, "language": "mixed"}
        except Exception:
            pass

        with tempfile.TemporaryDirectory() as tmp_dir:
            input_path = Path(tmp_dir) / "input.pdf"
            input_path.write_bytes(pdf_bytes)
            for page_path in sorted(Path(tmp_dir).glob("*.png")):
                page_path.unlink(missing_ok=True)
            try:
                from pdf2image import convert_from_path

                images = convert_from_path(str(input_path))
                page_results = []
                for image in images:
                    image_bytes = io.BytesIO()
                    image.save(image_bytes, format="PNG")
                    result = self.extract_text_from_image(image_bytes.getvalue())
                    page_results.append(result.get("text", ""))
                text = "\n\n".join(page_results).strip()
                return {"status": "ok", "engine": self._engine_name or "pdf-pages", "text": text, "language": "mixed"}
            except Exception as exc:
                return {"status": "error", "engine": "pdf-fallback", "text": "", "message": str(exc)}

    def extract_text(self, file_bytes: bytes, file_name: str) -> dict[str, Any]:
        ext = Path(file_name).suffix.lower()
        if ext == ".pdf":
            return self.extract_text_from_pdf(file_bytes)
        return self.extract_text_from_image(file_bytes)


ocr_service = OCRService()
