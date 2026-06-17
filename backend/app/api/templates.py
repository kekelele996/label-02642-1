"""
Templates API
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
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
    is_custom: bool = False


class TemplateDetail(TemplateInfo):
    xml_content: str


class CreateTemplateRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str = Field(default="", max_length=500)
    category: str = Field(default="自定义", max_length=50)
    xml_content: str = Field(..., min_length=1)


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


@router.post("", response_model=TemplateDetail)
async def create_template(request: CreateTemplateRequest):
    """创建自定义模板"""
    logger.info(f"创建模板: {request.name}")

    template = template_manager.create_template(
        name=request.name,
        description=request.description,
        category=request.category,
        xml_content=request.xml_content
    )
    logger.info(f"模板创建成功: {template['id']}")
    return template


@router.delete("/{template_id}")
async def delete_template(template_id: str):
    """删除自定义模板"""
    logger.info(f"删除模板: {template_id}")

    template = template_manager.get_template(template_id)
    if not template:
        raise HTTPException(status_code=404, detail="模板不存在")

    if not template.get('is_custom', False):
        raise HTTPException(status_code=400, detail="预置模板不能删除")

    success = template_manager.delete_template(template_id)
    if not success:
        raise HTTPException(status_code=404, detail="模板不存在")

    return {"message": "删除成功"}
