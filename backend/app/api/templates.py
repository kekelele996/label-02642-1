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
    is_custom: bool = False


class TemplateDetail(TemplateInfo):
    xml_content: str


class SaveTemplateRequest(BaseModel):
    name: str
    description: Optional[str] = ""
    xml_content: str


@router.get("", response_model=List[TemplateInfo])
async def list_templates():
    templates = template_manager.list_templates()
    logger.debug(f"返回模板列表，数量: {len(templates)}")
    return templates


@router.get("/{template_id}", response_model=TemplateDetail)
async def get_template(template_id: str):
    logger.info(f"获取模板: {template_id}")

    template = template_manager.get_template(template_id)
    if not template:
        logger.warning(f"模板不存在: {template_id}")
        raise HTTPException(status_code=404, detail="模板不存在")

    is_custom = template_id.startswith("custom-")
    return TemplateDetail(
        id=template['id'],
        name=template['name'],
        description=template.get('description', ''),
        category=template.get('category', ''),
        xml_content=template['xml_content'],
        is_custom=is_custom,
    )


@router.post("", response_model=TemplateDetail, status_code=201)
async def save_template(req: SaveTemplateRequest):
    logger.info(f"保存自定义模板: {req.name}")

    if not req.name.strip():
        raise HTTPException(status_code=400, detail="模板名称不能为空")
    if not req.xml_content.strip():
        raise HTTPException(status_code=400, detail="XML 内容不能为空")

    tpl = template_manager.save_template(
        name=req.name.strip(),
        description=req.description.strip() if req.description else "",
        xml_content=req.xml_content,
    )
    return TemplateDetail(
        id=tpl['id'],
        name=tpl['name'],
        description=tpl.get('description', ''),
        category=tpl.get('category', '自定义'),
        xml_content=tpl['xml_content'],
        is_custom=True,
    )


@router.delete("/{template_id}", status_code=204)
async def delete_template(template_id: str):
    logger.info(f"删除自定义模板: {template_id}")

    if not template_id.startswith("custom-"):
        raise HTTPException(status_code=400, detail="预置模板不可删除")

    deleted = template_manager.delete_template(template_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="模板不存在")
