"""
Template Manager Service
管理PDF模板
"""
import json
import os
import time
import uuid
from typing import Dict, List, Optional

from app.core.config import settings


class TemplateManager:
    """模板管理器"""
    
    def __init__(self):
        self._preset_templates = self._init_preset_templates()
        self._custom_templates = self._load_custom_templates()
    
    def _init_preset_templates(self) -> Dict:
        """初始化预置模板"""
        return {
            'simple-report': {
                'id': 'simple-report',
                'name': '简单报告',
                'description': '基础的报告模板，包含标题和段落',
                'category': '报告',
                'is_preset': True,
                'xml_content': '''<?xml version="1.0" encoding="UTF-8"?>
<pdf>
  <page size="A4" orientation="portrait" margin="2cm">
    <title level="1" align="center" color="#333333">报告标题</title>
    <spacer height="20"/>
    <paragraph font-size="12" line-height="1.8" align="justify">
      这是报告的正文内容。您可以在这里添加详细的描述和说明。支持中文显示，可以设置字体大小、行高、对齐方式等属性。
    </paragraph>
    <spacer height="12"/>
    <paragraph font-size="12" line-height="1.8">
      第二段落的内容...
    </paragraph>
  </page>
</pdf>'''
            },
            'invoice': {
                'id': 'invoice',
                'name': '发票模板',
                'description': '带表格的发票模板',
                'category': '商务',
                'is_preset': True,
                'xml_content': '''<?xml version="1.0" encoding="UTF-8"?>
<pdf>
  <page size="A4" orientation="portrait" margin="1.5cm">
    <title level="1" align="center">发票</title>
    <spacer height="20"/>
    
    <paragraph font-size="11" align="right">
      发票编号: {invoice_no}
    </paragraph>
    <paragraph font-size="11" align="right">
      日期: {date}
    </paragraph>
    
    <spacer height="20"/>
    
    <table border="1" header-rows="1" header-background="#4A90A4">
      <row>
        <cell align="center">项目</cell>
        <cell align="center">数量</cell>
        <cell align="center">单价</cell>
        <cell align="center">金额</cell>
      </row>
      <row>
        <cell>商品A</cell>
        <cell align="center">2</cell>
        <cell align="right">100.00</cell>
        <cell align="right">200.00</cell>
      </row>
      <row>
        <cell>商品B</cell>
        <cell align="center">1</cell>
        <cell align="right">150.00</cell>
        <cell align="right">150.00</cell>
      </row>
      <row>
        <cell align="right">合计</cell>
        <cell></cell>
        <cell></cell>
        <cell align="right">350.00</cell>
      </row>
    </table>
    
    <spacer height="30"/>
    <paragraph font-size="10" color="#666666" align="center">
      感谢您的惠顾！
    </paragraph>
  </page>
</pdf>'''
            },
            'contract': {
                'id': 'contract',
                'name': '合同模板',
                'description': '标准合同文档模板',
                'category': '法律',
                'is_preset': True,
                'xml_content': '''<?xml version="1.0" encoding="UTF-8"?>
<pdf>
  <page size="A4" orientation="portrait" margin="2.5cm">
    <title level="1" align="center">合作协议</title>
    <spacer height="30"/>
    
    <paragraph font-size="12" line-height="2" indent="24">
      甲方：{party_a}
    </paragraph>
    <paragraph font-size="12" line-height="2" indent="24">
      乙方：{party_b}
    </paragraph>
    
    <spacer height="20"/>
    
    <title level="2">第一条 合作内容</title>
    <paragraph font-size="12" line-height="1.8" indent="24">
      经甲乙双方友好协商，就以下事项达成一致意见，并签订本协议。
    </paragraph>
    
    <spacer height="12"/>
    
    <title level="2">第二条 合作期限</title>
    <paragraph font-size="12" line-height="1.8" indent="24">
      本协议有效期为自签订之日起一年。
    </paragraph>
    
    <spacer height="12"/>
    
    <title level="2">第三条 双方权利与义务</title>
    <list type="ordered" font-size="12" indent="24">
      <item>甲方应按时支付合作费用</item>
      <item>乙方应按约定提供服务</item>
      <item>双方应保守商业秘密</item>
    </list>
    
    <spacer height="40"/>
    
    <table border="0">
      <row>
        <cell>甲方签字：____________</cell>
        <cell>乙方签字：____________</cell>
      </row>
      <row>
        <cell>日期：____________</cell>
        <cell>日期：____________</cell>
      </row>
    </table>
  </page>
</pdf>'''
            },
            'resume': {
                'id': 'resume',
                'name': '简历模板',
                'description': '个人简历模板',
                'category': '个人',
                'is_preset': True,
                'xml_content': '''<?xml version="1.0" encoding="UTF-8"?>
<pdf>
  <page size="A4" orientation="portrait" margin="2cm">
    <title level="1" align="center" color="#2C3E50">{name}</title>
    <paragraph font-size="11" align="center" color="#7F8C8D">
      {phone} | {email} | {location}
    </paragraph>
    
    <spacer height="20"/>
    <line color="#3498DB" thickness="2"/>
    
    <title level="2" color="#2C3E50">教育背景</title>
    <paragraph font-size="12" line-height="1.6">
      {university} - {major}
    </paragraph>
    <paragraph font-size="11" color="#7F8C8D">
      {edu_period}
    </paragraph>
    
    <spacer height="15"/>
    
    <title level="2" color="#2C3E50">工作经历</title>
    <paragraph font-size="12" line-height="1.6" font-weight="bold">
      {company} - {position}
    </paragraph>
    <paragraph font-size="11" color="#7F8C8D">
      {work_period}
    </paragraph>
    <list type="unordered" font-size="11">
      <item>负责产品核心功能开发</item>
      <item>参与系统架构设计</item>
      <item>带领团队完成项目交付</item>
    </list>
    
    <spacer height="15"/>
    
    <title level="2" color="#2C3E50">技能特长</title>
    <paragraph font-size="12" line-height="1.6">
      编程语言：Python, JavaScript, Java
    </paragraph>
    <paragraph font-size="12" line-height="1.6">
      框架技术：FastAPI, Vue.js, Spring Boot
    </paragraph>
  </page>
</pdf>'''
            },
            'blank': {
                'id': 'blank',
                'name': '空白模板',
                'description': '空白PDF模板，自由编辑',
                'category': '基础',
                'is_preset': True,
                'xml_content': '''<?xml version="1.0" encoding="UTF-8"?>
<pdf>
  <page size="A4" orientation="portrait" margin="2cm">
    <!-- 在这里添加您的内容 -->
    <title level="1" align="center">标题</title>
    <paragraph>正文内容</paragraph>
  </page>
</pdf>'''
            },
        }
    
    @property
    def _custom_templates_path(self) -> str:
        """自定义模板存储文件路径"""
        return os.path.join(settings.TEMPLATES_DIR, 'custom_templates.json')
    
    def _ensure_templates_dir(self):
        """确保模板目录存在"""
        os.makedirs(settings.TEMPLATES_DIR, exist_ok=True)
    
    def _load_custom_templates(self) -> Dict:
        """从文件加载自定义模板"""
        self._ensure_templates_dir()
        path = self._custom_templates_path
        if not os.path.exists(path):
            return {}
        try:
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return data if isinstance(data, dict) else {}
        except (json.JSONDecodeError, IOError):
            return {}
    
    def _save_custom_templates(self):
        """保存自定义模板到文件"""
        self._ensure_templates_dir()
        path = self._custom_templates_path
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(self._custom_templates, f, ensure_ascii=False, indent=2)
    
    def _get_all_templates(self) -> Dict:
        """获取所有模板（预置 + 自定义）"""
        all_templates = dict(self._preset_templates)
        all_templates.update(self._custom_templates)
        return all_templates
    
    def list_templates(self) -> List[Dict]:
        """获取模板列表"""
        all_templates = self._get_all_templates()
        return [
            {
                'id': t['id'],
                'name': t['name'],
                'description': t['description'],
                'category': t['category'],
                'is_preset': t.get('is_preset', False),
            }
            for t in all_templates.values()
        ]
    
    def get_template(self, template_id: str) -> Optional[Dict]:
        """获取模板详情"""
        all_templates = self._get_all_templates()
        return all_templates.get(template_id)
    
    def create_template(self, name: str, description: str, category: str, xml_content: str) -> Dict:
        """创建自定义模板"""
        template_id = f'tpl-{uuid.uuid4().hex}'
        
        template = {
            'id': template_id,
            'name': name,
            'description': description,
            'category': category,
            'is_preset': False,
            'xml_content': xml_content,
            'created_at': int(time.time()),
        }
        
        self._custom_templates[template_id] = template
        self._save_custom_templates()
        
        return template
    
    def delete_template(self, template_id: str) -> bool:
        """删除自定义模板"""
        if template_id not in self._custom_templates:
            return False
        del self._custom_templates[template_id]
        self._save_custom_templates()
        return True
