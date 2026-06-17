"""
XML Parser Service
解析XML配置为PDF数据结构
"""
from lxml import etree
from typing import Dict, Any, List
import re


class XMLParser:
    """XML配置解析器"""
    
    # 支持的页面尺寸
    PAGE_SIZES = {
        'A4': (595.27, 841.89),
        'A3': (841.89, 1190.55),
        'A5': (419.53, 595.27),
        'LETTER': (612, 792),
        'LEGAL': (612, 1008),
    }
    
    def parse(self, xml_content: str) -> Dict[str, Any]:
        """解析XML内容"""
        try:
            root = etree.fromstring(xml_content.encode('utf-8'))
        except etree.XMLSyntaxError as e:
            raise ValueError(f"XML语法错误: {str(e)}")
        
        if root.tag != 'pdf':
            raise ValueError("根元素必须是 <pdf>")
        
        return self._parse_pdf(root)
    
    def _parse_pdf(self, root) -> Dict[str, Any]:
        """解析PDF根元素"""
        pdf_config = {
            'pages': [],
            'metadata': {},
            'styles': {}
        }
        
        # 解析元数据
        for meta in root.findall('metadata/*'):
            pdf_config['metadata'][meta.tag] = meta.text
        
        # 解析全局样式
        styles_elem = root.find('styles')
        if styles_elem is not None:
            pdf_config['styles'] = self._parse_styles(styles_elem)
        
        # 解析页面
        for page_elem in root.findall('page'):
            pdf_config['pages'].append(self._parse_page(page_elem))
        
        # 如果没有page元素，将root下的元素作为单页内容
        if not pdf_config['pages']:
            default_page = self._create_default_page(root)
            pdf_config['pages'].append(default_page)
        
        return pdf_config
    
    def _parse_page(self, page_elem) -> Dict[str, Any]:
        """解析页面元素"""
        page = {
            'size': page_elem.get('size', 'A4').upper(),
            'orientation': page_elem.get('orientation', 'portrait'),
            'margin': self._parse_margin(page_elem.get('margin', '2cm')),
            'background': page_elem.get('background'),
            'header': None,
            'footer': None,
            'elements': []
        }
        
        # 解析页眉
        header_elem = page_elem.find('header')
        if header_elem is not None:
            page['header'] = self._parse_header_footer(header_elem)
        
        # 解析页脚
        footer_elem = page_elem.find('footer')
        if footer_elem is not None:
            page['footer'] = self._parse_header_footer(footer_elem)
        
        # 解析内容元素
        for child in page_elem:
            if child.tag not in ('header', 'footer'):
                element = self._parse_element(child)
                if element:
                    page['elements'].append(element)
        
        return page
    
    def _create_default_page(self, root) -> Dict[str, Any]:
        """创建默认页面"""
        page = {
            'size': root.get('size', 'A4').upper(),
            'orientation': root.get('orientation', 'portrait'),
            'margin': self._parse_margin(root.get('margin', '2cm')),
            'background': root.get('background'),
            'header': None,
            'footer': None,
            'elements': []
        }
        
        for child in root:
            if child.tag not in ('metadata', 'styles', 'header', 'footer'):
                element = self._parse_element(child)
                if element:
                    page['elements'].append(element)
        
        return page
    
    def _parse_element(self, elem) -> Dict[str, Any]:
        """解析内容元素"""
        tag = elem.tag
        
        parsers = {
            'title': self._parse_title,
            'paragraph': self._parse_paragraph,
            'text': self._parse_text,
            'table': self._parse_table,
            'image': self._parse_image,
            'list': self._parse_list,
            'spacer': self._parse_spacer,
            'line': self._parse_line,
            'pagebreak': lambda e: {'type': 'pagebreak'},
        }
        
        parser = parsers.get(tag)
        if parser:
            return parser(elem)
        return None
    
    def _parse_title(self, elem) -> Dict[str, Any]:
        """解析标题"""
        level = int(elem.get('level', '1'))
        font_sizes = {1: 24, 2: 20, 3: 18, 4: 16, 5: 14, 6: 12}
        
        return {
            'type': 'title',
            'text': elem.text or '',
            'level': level,
            'font_size': int(elem.get('font-size', font_sizes.get(level, 16))),
            'font_family': elem.get('font-family', 'Helvetica'),
            'font_weight': elem.get('font-weight', 'bold'),
            'color': elem.get('color', '#000000'),
            'align': elem.get('align', 'left'),
            'margin_top': self._parse_unit(elem.get('margin-top', '12pt')),
            'margin_bottom': self._parse_unit(elem.get('margin-bottom', '6pt')),
        }
    
    def _parse_paragraph(self, elem) -> Dict[str, Any]:
        """解析段落"""
        return {
            'type': 'paragraph',
            'text': (elem.text or '').strip(),
            'font_size': int(elem.get('font-size', '12')),
            'font_family': elem.get('font-family', 'Helvetica'),
            'color': elem.get('color', '#000000'),
            'align': elem.get('align', 'left'),
            'line_height': float(elem.get('line-height', '1.5')),
            'indent': self._parse_unit(elem.get('indent', '0')),
            'margin_top': self._parse_unit(elem.get('margin-top', '0')),
            'margin_bottom': self._parse_unit(elem.get('margin-bottom', '6pt')),
        }
    
    def _parse_text(self, elem) -> Dict[str, Any]:
        """解析文本"""
        return {
            'type': 'text',
            'text': elem.text or '',
            'font_size': int(elem.get('font-size', '12')),
            'font_family': elem.get('font-family', 'Helvetica'),
            'color': elem.get('color', '#000000'),
            'align': elem.get('align', 'left'),
        }
    
    def _parse_table(self, elem) -> Dict[str, Any]:
        """解析表格"""
        rows = []
        for row_elem in elem.findall('row'):
            cells = []
            for cell_elem in row_elem.findall('cell'):
                cells.append({
                    'text': cell_elem.text or '',
                    'colspan': int(cell_elem.get('colspan', '1')),
                    'rowspan': int(cell_elem.get('rowspan', '1')),
                    'align': cell_elem.get('align', 'left'),
                    'background': cell_elem.get('background'),
                })
            rows.append(cells)
        
        return {
            'type': 'table',
            'rows': rows,
            'width': elem.get('width', '100%'),
            'border': int(elem.get('border', '1')),
            'border_color': elem.get('border-color', '#000000'),
            'cell_padding': self._parse_unit(elem.get('cell-padding', '5pt')),
            'header_rows': int(elem.get('header-rows', '0')),
            'header_background': elem.get('header-background', '#f0f0f0'),
        }
    
    def _parse_image(self, elem) -> Dict[str, Any]:
        """解析图片"""
        return {
            'type': 'image',
            'src': elem.get('src', ''),
            'width': self._parse_unit(elem.get('width')) if elem.get('width') else None,
            'height': self._parse_unit(elem.get('height')) if elem.get('height') else None,
            'align': elem.get('align', 'left'),
            'margin_top': self._parse_unit(elem.get('margin-top', '0')),
            'margin_bottom': self._parse_unit(elem.get('margin-bottom', '0')),
        }
    
    def _parse_list(self, elem) -> Dict[str, Any]:
        """解析列表"""
        items = []
        for item_elem in elem.findall('item'):
            items.append(item_elem.text or '')
        
        return {
            'type': 'list',
            'items': items,
            'ordered': elem.get('type', 'unordered') == 'ordered',
            'font_size': int(elem.get('font-size', '12')),
            'indent': self._parse_unit(elem.get('indent', '20pt')),
        }
    
    def _parse_spacer(self, elem) -> Dict[str, Any]:
        """解析间隔"""
        return {
            'type': 'spacer',
            'height': self._parse_unit(elem.get('height', '12pt')),
        }
    
    def _parse_line(self, elem) -> Dict[str, Any]:
        """解析分割线"""
        return {
            'type': 'line',
            'width': elem.get('width', '100%'),
            'thickness': self._parse_unit(elem.get('thickness', '1pt')),
            'color': elem.get('color', '#000000'),
            'margin_top': self._parse_unit(elem.get('margin-top', '6pt')),
            'margin_bottom': self._parse_unit(elem.get('margin-bottom', '6pt')),
        }
    
    def _parse_header_footer(self, elem) -> Dict[str, Any]:
        """解析页眉/页脚"""
        elements = []
        for child in elem:
            element = self._parse_element(child)
            if element:
                elements.append(element)
        
        # 如果只有文本内容
        if not elements and elem.text:
            elements.append({
                'type': 'text',
                'text': elem.text.strip(),
                'font_size': int(elem.get('font-size', '10')),
                'align': elem.get('align', 'center'),
            })
        
        return {
            'elements': elements,
            'height': self._parse_unit(elem.get('height', '30pt')),
        }
    
    def _parse_styles(self, elem) -> Dict[str, Any]:
        """解析全局样式"""
        styles = {}
        for style_elem in elem:
            styles[style_elem.tag] = dict(style_elem.attrib)
        return styles
    
    def _parse_margin(self, margin_str: str) -> Dict[str, float]:
        """解析边距"""
        if not margin_str:
            return {'top': 72, 'right': 72, 'bottom': 72, 'left': 72}
        
        parts = margin_str.split()
        values = [self._parse_unit(p) for p in parts]
        
        if len(values) == 1:
            return {'top': values[0], 'right': values[0], 'bottom': values[0], 'left': values[0]}
        elif len(values) == 2:
            return {'top': values[0], 'right': values[1], 'bottom': values[0], 'left': values[1]}
        elif len(values) == 4:
            return {'top': values[0], 'right': values[1], 'bottom': values[2], 'left': values[3]}
        else:
            return {'top': 72, 'right': 72, 'bottom': 72, 'left': 72}
    
    def _parse_unit(self, value: str) -> float:
        """解析单位值，返回点(pt)"""
        if not value:
            return 0
        
        value = str(value).strip().lower()
        
        # 纯数字
        if value.replace('.', '').replace('-', '').isdigit():
            return float(value)
        
        # 匹配数值和单位
        match = re.match(r'([+-]?\d*\.?\d+)\s*(pt|px|cm|mm|in|%)?', value)
        if not match:
            return 0
        
        num = float(match.group(1))
        unit = match.group(2) or 'pt'
        
        conversions = {
            'pt': 1,
            'px': 0.75,
            'cm': 28.35,
            'mm': 2.835,
            'in': 72,
            '%': 1,  # 百分比需要上下文处理
        }
        
        return num * conversions.get(unit, 1)
    
    def validate(self, xml_content: str) -> Dict[str, Any]:
        """验证XML格式"""
        errors = []
        
        try:
            root = etree.fromstring(xml_content.encode('utf-8'))
            
            if root.tag != 'pdf':
                errors.append("根元素必须是 <pdf>")
            
            # 检查必要元素
            has_content = len(root) > 0
            if not has_content:
                errors.append("PDF必须包含至少一个内容元素")
            
        except etree.XMLSyntaxError as e:
            errors.append(f"XML语法错误: {str(e)}")
        
        return {
            'valid': len(errors) == 0,
            'message': '验证通过' if not errors else '验证失败',
            'errors': errors
        }
    
    def bind_data(self, pdf_config: Dict, data: Dict) -> Dict:
        """绑定数据到模板"""
        import json
        
        def replace_vars(obj):
            if isinstance(obj, str):
                # 替换 {variable} 形式的占位符
                for key, value in data.items():
                    obj = obj.replace(f'{{{key}}}', str(value))
                return obj
            elif isinstance(obj, dict):
                return {k: replace_vars(v) for k, v in obj.items()}
            elif isinstance(obj, list):
                return [replace_vars(item) for item in obj]
            return obj
        
        return replace_vars(pdf_config)
