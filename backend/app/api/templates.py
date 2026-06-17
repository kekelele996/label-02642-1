"""
Templates API
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from app.services.template_manager import TemplateManager
from app.core.logging import get_logger

router = APIRouter()
logger = get_logger(__name__)

template_manager = TemplateManager()


class TemplateInfo(BaseModel):
    id: str
    name: str
    description: str
    category: str


class TemplateDetail(TemplateInfo):
    xml_content: str


@router.get("", response_model=List[TemplateInfo])
async def list_templates():
    """获取模板列表"""
    templates = template_manager.list_templates()
    logger.debug(f"返回模板列表，数量: {len(templates)}")
    return templates


@router.get("/{template_id}", response_model=TemplateDetail)
async def get_template(template_id: str):
    """获取模板详情"""
    logger.info(f"获取模板: {template_id}")
    
    template = template_manager.get_template(template_id)
    if not template:
        logger.warning(f"模板不存在: {template_id}")
        raise HTTPException(status_code=404, detail="模板不存在")
    
    return template
