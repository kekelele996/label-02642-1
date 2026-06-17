"""
API Routes
"""
from fastapi import APIRouter
from app.api.generate import router as generate_router
from app.api.templates import router as templates_router
from app.api.validate import router as validate_router

router = APIRouter()

router.include_router(generate_router, tags=["Generate"])
router.include_router(templates_router, prefix="/templates", tags=["Templates"])
router.include_router(validate_router, tags=["Validate"])
