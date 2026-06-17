"""
PDF Generator Service
基于ReportLab生成PDF
"""
from io import BytesIO
from typing import Dict, Any, List, Tuple, Optional
from reportlab.lib.pagesizes import A4, A3, A5, LETTER, LEGAL, landscape
from reportlab.lib.units import cm, mm, inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    Image, PageBreak, ListFlowable, ListItem, HRFlowable
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
import os
import glob
import urllib.request
import logging

logger = logging.getLogger(__name__)


class PDFGenerator:
    """PDF生成器"""
    
    PAGE_SIZES = {
        'A4': A4,
        'A3': A3,
        'A5': A5,
        'LETTER': LETTER,
        'LEGAL': LEGAL,
    }
    
    ALIGNMENTS = {
        'left': TA_LEFT,
        'center': TA_CENTER,
        'right': TA_RIGHT,
        'justify': TA_JUSTIFY,
    }
    
    # 开源中文字体下载地址 (阿里巴巴普惠体)
    FONT_URLS = [
        # 思源黑体 (Google Fonts CDN)
        "https://github.com/googlefonts/noto-cjk/raw/main/Sans/OTF/SimplifiedChinese/NotoSansSC-Regular.otf",
        # 备用：阿里云镜像
        "https://at.alicdn.com/t/webfont_exlgmqp56hk.ttf",
    ]
    
    def __init__(self):
        self.chinese_font = self._register_chinese_font()
        self.styles = getSampleStyleSheet()
        self._add_custom_styles()
    
    def _download_font(self, url: str, save_path: str) -> bool:
        """下载字体文件"""
        try:
            logger.info(f"正在下载字体: {url}")
            urllib.request.urlretrieve(url, save_path)
            logger.info(f"字体下载成功: {save_path}")
            return True
        except Exception as e:
            logger.warning(f"字体下载失败 {url}: {e}")
            return False
    
    def _register_chinese_font(self) -> str:
        """注册中文字体，返回可用的字体名称"""
        
        # 字体目录
        font_dir = "/app/fonts"
        if not os.path.exists(font_dir):
            font_dir = os.path.join(os.path.dirname(__file__), "..", "..", "fonts")
            os.makedirs(font_dir, exist_ok=True)
        
        local_font_path = os.path.join(font_dir, "chinese_font.ttf")
        
        # 方法1: 检查本地已下载的字体
        if os.path.exists(local_font_path):
            try:
                pdfmetrics.registerFont(TTFont('ChineseFont', local_font_path))
                logger.info(f"✓ 使用本地字体: {local_font_path}")
                return 'ChineseFont'
            except Exception as e:
                logger.warning(f"本地字体注册失败: {e}")
        
        # 方法2: 尝试使用 CID 字体 (ReportLab 内置)
        cid_fonts = ['STSong-Light', 'HeiseiMin-W3', 'HeiseiKakuGo-W5', 'MSung-Light']
        for cid_font in cid_fonts:
            try:
                pdfmetrics.registerFont(UnicodeCIDFont(cid_font))
                logger.info(f"✓ 使用内置 CID 字体: {cid_font}")
                return cid_font
            except Exception:
                continue
        
        # 方法3: 查找系统字体
        font_search_paths = [
            '/usr/share/fonts/opentype/noto/*.otf',
            '/usr/share/fonts/truetype/noto/*.ttf',
            '/usr/share/fonts/noto-cjk/*.ttc',
            '/usr/share/fonts/truetype/droid/*.ttf',
            '/System/Library/Fonts/PingFang.ttc',
            '/System/Library/Fonts/STHeiti*.ttc',
        ]
        
        for pattern in font_search_paths:
            for font_path in glob.glob(pattern, recursive=True):
                if os.path.exists(font_path):
                    try:
                        if font_path.endswith('.ttc'):
                            pdfmetrics.registerFont(TTFont('ChineseFont', font_path, subfontIndex=0))
                        else:
                            pdfmetrics.registerFont(TTFont('ChineseFont', font_path))
                        logger.info(f"✓ 使用系统字体: {font_path}")
                        return 'ChineseFont'
                    except Exception as e:
                        logger.warning(f"字体注册失败 {font_path}: {e}")
                        continue
        
        # 方法4: 尝试下载开源字体
        for url in self.FONT_URLS:
            if self._download_font(url, local_font_path):
                try:
                    pdfmetrics.registerFont(TTFont('ChineseFont', local_font_path))
                    logger.info(f"✓ 使用下载的字体: {local_font_path}")
                    return 'ChineseFont'
                except Exception as e:
                    logger.warning(f"下载字体注册失败: {e}")
                    continue
        
        # 最后回退
        logger.warning("⚠ 未找到中文字体，回退到 Helvetica (中文将显示为方块)")
        return 'Helvetica'
    
    def _add_custom_styles(self):
        """添加自定义样式"""
        font_name = self.chinese_font
        
        # 基础中文样式
        self.styles.add(ParagraphStyle(
            name='ChineseNormal',
            fontName=font_name,
            fontSize=12,
            leading=18,
        ))
        
        # 标题样式 H1-H6
        for i in range(1, 7):
            font_size = 24 - (i - 1) * 2
            self.styles.add(ParagraphStyle(
                name=f'ChineseH{i}',
                fontName=font_name,
                fontSize=font_size,
                leading=font_size * 1.3,
                spaceAfter=6,
                spaceBefore=12,
            ))
    
    def generate(self, pdf_config: Dict[str, Any]) -> bytes:
        """生成PDF"""
        buffer = BytesIO()
        
        # 获取第一页配置
        first_page = pdf_config['pages'][0] if pdf_config['pages'] else {}
        page_size = self._get_page_size(first_page)
        margin = first_page.get('margin', {'top': 72, 'right': 72, 'bottom': 72, 'left': 72})
        
        # 创建文档
        doc = SimpleDocTemplate(
            buffer,
            pagesize=page_size,
            topMargin=margin['top'],
            rightMargin=margin['right'],
            bottomMargin=margin['bottom'],
            leftMargin=margin['left'],
        )
        
        # 构建内容
        story = []
        for page_config in pdf_config['pages']:
            page_story = self._build_page(page_config, doc)
            story.extend(page_story)
        
        # 生成PDF
        if story:
            doc.build(story)
        else:
            doc.build([Spacer(1, 1)])
        
        return buffer.getvalue()
    
    def _get_page_size(self, page_config: Dict) -> Tuple[float, float]:
        """获取页面尺寸"""
        size_name = page_config.get('size', 'A4').upper()
        size = self.PAGE_SIZES.get(size_name, A4)
        
        if page_config.get('orientation') == 'landscape':
            size = landscape(size)
        
        return size
    
    def _build_page(self, page_config: Dict, doc) -> List:
        """构建页面内容"""
        story = []
        
        for element in page_config.get('elements', []):
            flowable = self._build_element(element, doc)
            if flowable:
                if isinstance(flowable, list):
                    story.extend(flowable)
                else:
                    story.append(flowable)
        
        return story
    
    def _build_element(self, element: Dict, doc) -> Any:
        """构建内容元素"""
        element_type = element.get('type')
        
        builders = {
            'title': self._build_title,
            'paragraph': self._build_paragraph,
            'text': self._build_text,
            'table': self._build_table,
            'image': self._build_image,
            'list': self._build_list,
            'spacer': self._build_spacer,
            'line': self._build_line,
            'pagebreak': lambda e, d: PageBreak(),
        }
        
        builder = builders.get(element_type)
        if builder:
            return builder(element, doc)
        return None
    
    def _build_title(self, element: Dict, doc) -> Paragraph:
        """构建标题"""
        level = element.get('level', 1)
        style_name = f'ChineseH{level}'
        
        if style_name not in self.styles.byName:
            style_name = f'Heading{level}' if f'Heading{level}' in self.styles.byName else 'Heading1'
        
        base_style = self.styles[style_name]
        
        style = ParagraphStyle(
            name=f'Title_{id(element)}',
            parent=base_style,
            fontName=self.chinese_font,
            fontSize=element.get('font_size', base_style.fontSize),
            textColor=HexColor(element.get('color', '#000000')),
            alignment=self.ALIGNMENTS.get(element.get('align', 'left'), TA_LEFT),
            spaceBefore=element.get('margin_top', 12),
            spaceAfter=element.get('margin_bottom', 6),
        )
        
        return Paragraph(element.get('text', ''), style)
    
    def _build_paragraph(self, element: Dict, doc) -> Paragraph:
        """构建段落"""
        font_size = element.get('font_size', 12)
        line_height = element.get('line_height', 1.5)
        
        style = ParagraphStyle(
            name=f'Para_{id(element)}',
            fontName=self.chinese_font,
            fontSize=font_size,
            leading=font_size * line_height,
            textColor=HexColor(element.get('color', '#000000')),
            alignment=self.ALIGNMENTS.get(element.get('align', 'left'), TA_LEFT),
            firstLineIndent=element.get('indent', 0),
            spaceBefore=element.get('margin_top', 0),
            spaceAfter=element.get('margin_bottom', 6),
        )
        
        text = element.get('text', '').replace('\n', '<br/>')
        return Paragraph(text, style)
    
    def _build_text(self, element: Dict, doc) -> Paragraph:
        """构建文本"""
        return self._build_paragraph(element, doc)
    
    def _build_table(self, element: Dict, doc) -> Optional[Table]:
        """构建表格"""
        rows = element.get('rows', [])
        if not rows:
            return None
        
        # 构建表格数据
        data = []
        for row in rows:
            row_data = []
            for cell in row:
                cell_text = cell.get('text', '') if isinstance(cell, dict) else str(cell)
                cell_style = ParagraphStyle(
                    name=f'Cell_{id(cell)}',
                    fontName=self.chinese_font,
                    fontSize=10,
                    leading=14,
                )
                row_data.append(Paragraph(cell_text, cell_style))
            data.append(row_data)
        
        # 计算列宽
        available_width = doc.width
        num_cols = max(len(row) for row in data) if data else 1
        col_width = available_width / num_cols
        
        table = Table(data, colWidths=[col_width] * num_cols)
        
        # 表格样式
        style_commands = [
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('BOTTOMPADDING', (0, 0), (-1, -1), element.get('cell_padding', 5)),
            ('TOPPADDING', (0, 0), (-1, -1), element.get('cell_padding', 5)),
            ('LEFTPADDING', (0, 0), (-1, -1), element.get('cell_padding', 5)),
            ('RIGHTPADDING', (0, 0), (-1, -1), element.get('cell_padding', 5)),
        ]
        
        if element.get('border', 1) > 0:
            border_color = HexColor(element.get('border_color', '#000000'))
            style_commands.extend([
                ('GRID', (0, 0), (-1, -1), element.get('border', 1), border_color),
            ])
        
        header_rows = element.get('header_rows', 0)
        if header_rows > 0:
            header_bg = HexColor(element.get('header_background', '#f0f0f0'))
            style_commands.extend([
                ('BACKGROUND', (0, 0), (-1, header_rows - 1), header_bg),
            ])
        
        table.setStyle(TableStyle(style_commands))
        return table
    
    def _build_image(self, element: Dict, doc) -> Optional[Image]:
        """构建图片"""
        src = element.get('src', '')
        if not src:
            return None
        
        try:
            img = Image(src)
            
            if element.get('width'):
                img.drawWidth = element['width']
            if element.get('height'):
                img.drawHeight = element['height']
            
            if element.get('width') and not element.get('height'):
                ratio = img.imageHeight / img.imageWidth if img.imageWidth else 1
                img.drawHeight = element['width'] * ratio
            
            return img
        except Exception as e:
            logger.error(f"Image load error: {e}")
            return None
    
    def _build_list(self, element: Dict, doc) -> Optional[ListFlowable]:
        """构建列表"""
        items = element.get('items', [])
        if not items:
            return None
        
        style = ParagraphStyle(
            name=f'List_{id(element)}',
            fontName=self.chinese_font,
            fontSize=element.get('font_size', 12),
            leading=element.get('font_size', 12) * 1.5,
        )
        
        list_items = [ListItem(Paragraph(item, style)) for item in items]
        
        bullet_type = 'I' if element.get('ordered') else 'bullet'
        return ListFlowable(list_items, bulletType=bullet_type)
    
    def _build_spacer(self, element: Dict, doc) -> Spacer:
        """构建间隔"""
        height = element.get('height', 12)
        return Spacer(1, height)
    
    def _build_line(self, element: Dict, doc) -> List:
        """构建分割线"""
        elements = []
        
        if element.get('margin_top', 0) > 0:
            elements.append(Spacer(1, element['margin_top']))
        
        line = HRFlowable(
            width=element.get('width', '100%'),
            thickness=element.get('thickness', 1),
            color=HexColor(element.get('color', '#000000')),
        )
        elements.append(line)
        
        if element.get('margin_bottom', 0) > 0:
            elements.append(Spacer(1, element['margin_bottom']))
        
        return elements
