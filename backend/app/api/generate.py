"""
PDF Generation API
"""
from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import Optional
import io

from app.services.pdf_generator import PDFGenerator
from app.services.xml_parser import XMLParser
from app.core.logging import get_logger

router = APIRouter()
logger = get_logger(__name__)


class GenerateRequest(BaseModel):
    xml_content: str
    data: Optional[dict] = None


@router.post("/generate")
async def generate_pdf(request: GenerateRequest):
    """根据XML配置生成PDF"""
    logger.info("收到PDF生成请求")
    
    try:
        # 解析XML
        parser = XMLParser()
        pdf_config = parser.parse(request.xml_content)
        logger.debug(f"XML解析成功，页数: {len(pdf_config.get('pages', []))}")
        
        # 数据绑定
        if request.data:
            pdf_config = parser.bind_data(pdf_config, request.data)
            logger.debug(f"数据绑定完成，变量数: {len(request.data)}")
        
        # 生成PDF
        generator = PDFGenerator()
        pdf_buffer = generator.generate(pdf_config)
        logger.info(f"PDF生成成功，大小: {len(pdf_buffer)} bytes")
        
        # 返回PDF文件流
        return StreamingResponse(
            io.BytesIO(pdf_buffer),
            media_type="application/pdf",
            headers={
                "Content-Disposition": "attachment; filename=generated.pdf"
            }
        )
    except ValueError as e:
        logger.warning(f"XML解析错误: {e}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"PDF生成失败: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"PDF生成失败: {str(e)}")
