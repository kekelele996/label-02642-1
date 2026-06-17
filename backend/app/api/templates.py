"""
Templates API
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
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
    type: str


class TemplateDetail(TemplateInfo):
    xml_content: str


class SaveTemplateRequest(BaseModel):
    name: str
    description: str = ""
    category: str = "自定义"
    xml_content: str
    template_id: Optional[str] = None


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
async def save_template(request: SaveTemplateRequest):
    """保存自定义模板"""
    logger.info(f"保存模板: {request.name}")
    
    try:
        template = template_manager.save_custom_template(
            name=request.name,
            description=request.description,
            category=request.category,
            xml_content=request.xml_content,
            template_id=request.template_id,
        )
        logger.info(f"模板保存成功: {template['id']}")
        return template
    except ValueError as e:
        logger.warning(f"模板保存失败: {e}")
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{template_id}")
async def delete_template(template_id: str):
    """删除自定义模板"""
    logger.info(f"删除模板: {template_id}")
    
    try:
        result = template_manager.delete_custom_template(template_id)
        if not result:
            raise HTTPException(status_code=404, detail="模板不存在")
        return {"success": True, "message": "模板删除成功"}
    except ValueError as e:
        logger.warning(f"模板删除失败: {e}")
        raise HTTPException(status_code=400, detail=str(e))
