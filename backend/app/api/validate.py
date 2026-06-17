"""
XML Validation API
"""
from fastapi import APIRouter
from pydantic import BaseModel
from app.services.xml_parser import XMLParser
from app.core.logging import get_logger

router = APIRouter()
logger = get_logger(__name__)


class ValidateRequest(BaseModel):
    xml_content: str


class ValidateResponse(BaseModel):
    valid: bool
    message: str
    errors: list = []


@router.post("/validate", response_model=ValidateResponse)
async def validate_xml(request: ValidateRequest):
    """校验XML格式"""
    logger.debug("收到XML校验请求")
    
    parser = XMLParser()
    result = parser.validate(request.xml_content)
    
    if result['valid']:
        logger.info("XML校验通过")
    else:
        logger.warning(f"XML校验失败: {result['errors']}")
    
    return ValidateResponse(**result)
