from fastapi import APIRouter

from app.api.v1.routes.health import router as health_router
from app.api.v1.routes.history import router as history_router
from app.api.v1.routes.ocr import router as ocr_router
from app.api.v1.routes.ollama import router as ollama_router
from app.api.v1.routes.sources import router as sources_router
from app.api.v1.routes.upload import router as upload_router
from app.api.v1.routes.verify import router as verify_router

router = APIRouter()
router.include_router(health_router)
router.include_router(verify_router)
router.include_router(upload_router)
router.include_router(history_router)
router.include_router(sources_router)
router.include_router(ocr_router)
router.include_router(ollama_router)
