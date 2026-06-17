# PDF XML Generator

基于XML配置的PDF生成器 - 通过灵活的XML配置文件定义PDF的格式和内容

---

## 1. How to Run

```bash
docker compose up --build -d
```

---

## 2. Services

| 服务 | URL | 说明 |
|------|-----|------|
| Web 界面 | http://localhost:8081 | PDF生成器前端 |
| API 服务 | http://localhost:8000 | 后端REST API |
| API 文档 | http://localhost:8000/docs | Swagger文档 |

---

## 3. 测试账号

本项目无需登录认证，直接访问即可使用。

---

## 4. 题目内容

> 使用Python语言开发，基于xml对pdf格式进行编排完成pdf的生成，可以灵活通用的配置xml文件实现对pdf格式的设置

---

## 5. 项目简介

PDF XML Generator 是一个基于XML配置的PDF文档生成工具，用户通过编写XML配置文件定义PDF的结构和样式，系统自动解析并生成对应的PDF文档。

### 核心功能

- **XML配置驱动**：通过XML定义PDF结构，无需编写代码
- **丰富的元素支持**：标题、段落、表格、图片、列表、分割线等
- **灵活的样式设置**：页面尺寸、边距、字体、颜色、对齐等
- **数据绑定**：支持JSON数据源与XML模板结合
- **实时预览**：Web界面即时预览PDF效果
- **模板库**：内置5个预置模板快速开始
- **自定义模板**：支持将当前XML保存为自定义模板，持久化存储，刷新不丢失

### XML配置示例

```xml
<?xml version="1.0" encoding="UTF-8"?>
<pdf>
  <page size="A4" orientation="portrait" margin="2cm">
    <title level="1" align="center" color="#333333">报告标题</title>
    <spacer height="20"/>
    <paragraph font-size="12" line-height="1.8" align="justify">
      这是报告的正文内容，支持中文显示。
    </paragraph>
    <table border="1" header-rows="1">
      <row>
        <cell>列1</cell>
        <cell>列2</cell>
      </row>
      <row>
        <cell>数据1</cell>
        <cell>数据2</cell>
      </row>
    </table>
  </page>
</pdf>
```

---

## 6. 技术栈

| 层级 | 技术 | 版本 |
|------|------|------|
| 后端语言 | Python | 3.11 |
| Web框架 | FastAPI | 0.109 |
| PDF引擎 | ReportLab | 4.1 |
| XML解析 | lxml | 5.1 |
| 前端框架 | Vue | 3.4 |
| 构建工具 | Vite | 5.0 |
| CSS框架 | Tailwind CSS | 3.4 |
| 代码编辑器 | Monaco Editor | 0.45 |
| 容器化 | Docker + Compose | - |

---

## 7. 项目结构

```
├── backend/                    # 后端服务
│   ├── app/
│   │   ├── api/               # API路由
│   │   │   ├── generate.py    # PDF生成接口
│   │   │   ├── validate.py    # XML校验接口
│   │   │   └── templates.py   # 模板接口
│   │   ├── services/          # 业务逻辑
│   │   │   ├── xml_parser.py  # XML解析器
│   │   │   ├── pdf_generator.py # PDF生成器
│   │   │   └── template_manager.py # 模板管理
│   │   ├── core/              # 核心配置
│   │   └── main.py            # 应用入口
│   ├── requirements.txt
│   └── Dockerfile
├── frontend-admin/             # 前端界面
│   ├── src/
│   │   ├── components/        # 组件
│   │   │   └── XmlEditor.vue  # XML编辑器
│   │   ├── utils/             # 工具
│   │   └── App.vue            # 主界面
│   ├── package.json
│   └── Dockerfile
├── docs/                       # 文档
│   ├── Requirements.md        # 需求文档
│   ├── Roadmap.md             # 路线图
│   ├── DesignSpec.md          # 设计规范
│   ├── AuditReport.md         # 审计报告
│   └── SelfTestReport.md      # 自测报告
├── docker-compose.yml          # Docker编排
└── README.md                   # 项目说明
```

---

## 8. API接口

| 接口 | 方法 | 描述 |
|------|------|------|
| `/api/generate` | POST | 根据XML生成PDF |
| `/api/validate` | POST | 校验XML格式 |
| `/api/templates` | GET | 获取模板列表（含预置和自定义） |
| `/api/templates` | POST | 保存/更新自定义模板 |
| `/api/templates/{id}` | GET | 获取模板详情 |
| `/api/templates/{id}` | DELETE | 删除自定义模板 |
| `/health` | GET | 健康检查 |

---

## 9. 自定义模板

### 9.1 功能说明

模板库包含两类模板：

- **预置模板（builtin）**：系统内置的5个模板，不可修改和删除
- **自定义模板（custom）**：用户自己保存的模板，可以随时删除

自定义模板支持：
- 将当前编辑的 XML 保存为新模板
- 与预置模板一起在左侧模板列表展示
- 持久化存储，页面刷新或服务重启后不丢失

### 9.2 保存自定义模板

**操作步骤：**

1. 在 XML 编辑器中编辑好模板内容
2. 点击顶部工具栏的 **"保存为模板"** 按钮
3. 在弹窗中填写模板信息：
   - **模板名称**（必填）：模板的显示名称
   - **模板分类**（可选，默认"自定义"）：用于归类模板
   - **模板描述**（可选）：模板的简要说明
4. 点击 **"保存"** 按钮

保存成功后，新模板会自动出现在左侧模板列表中，并带有"自定义"标签标识。

**API 调用示例：**

```bash
curl -X POST http://localhost:8000/api/templates \
  -H "Content-Type: application/json" \
  -d '{
    "name": "我的报告模板",
    "description": "自定义的报告模板",
    "category": "自定义",
    "xml_content": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<pdf>...</pdf>"
  }'
```

**响应示例：**

```json
{
  "id": "custom-a1b2c3d4",
  "name": "我的报告模板",
  "description": "自定义的报告模板",
  "category": "自定义",
  "type": "custom",
  "xml_content": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<pdf>...</pdf>"
}
```

### 9.3 删除自定义模板

**操作步骤：**

1. 在左侧模板列表中找到要删除的自定义模板
2. 点击模板卡片右侧的 **删除图标**（垃圾桶图标）
3. 在确认弹窗中点击 **"确定"**

> 注意：预置模板不可删除，因此不会显示删除按钮。

**API 调用示例：**

```bash
curl -X DELETE http://localhost:8000/api/templates/custom-a1b2c3d4
```

**响应示例：**

```json
{
  "success": true,
  "message": "模板删除成功"
}
```

### 9.4 持久化机制

自定义模板通过以下方式保证数据持久化：

**存储方式：**
- 自定义模板以 JSON 文件形式存储在后端容器的 `/app/templates/custom_templates.json`
- 文件路径由配置项 `TEMPLATES_DIR` 控制，默认为 `/app/templates`

**Docker 部署：**
- `docker-compose.yml` 中配置了 `template-data` volume，挂载到 `/app/templates` 目录
- 容器重启或重新构建后，自定义模板数据不会丢失
- 相关 volume 配置：
  ```yaml
  volumes:
    - template-data:/app/templates
  
  volumes:
    template-data:
      driver: local
  ```

**数据结构：**

```json
{
  "custom-a1b2c3d4": {
    "id": "custom-a1b2c3d4",
    "name": "模板名称",
    "description": "模板描述",
    "category": "自定义",
    "xml_content": "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<pdf>...</pdf>"
  }
}
```

### 9.5 模板列表接口说明

`GET /api/templates` 返回的模板列表中，每个模板包含 `type` 字段：

- `builtin`：预置模板
- `custom`：自定义模板

前端根据 `type` 字段展示不同的标签和操作按钮。

---

## 10. 支持的XML元素

| 元素 | 说明 | 属性 |
|------|------|------|
| `<page>` | 页面 | size, orientation, margin, background |
| `<title>` | 标题 | level, align, color, font-size |
| `<paragraph>` | 段落 | font-size, line-height, align, color, indent |
| `<table>` | 表格 | border, header-rows, cell-padding |
| `<row>` | 表格行 | - |
| `<cell>` | 单元格 | colspan, rowspan, align, background |
| `<image>` | 图片 | src, width, height, align |
| `<list>` | 列表 | type(ordered/unordered), font-size |
| `<item>` | 列表项 | - |
| `<spacer>` | 间隔 | height |
| `<line>` | 分割线 | width, thickness, color |
| `<pagebreak>` | 分页 | - |
| `<header>` | 页眉 | height |
| `<footer>` | 页脚 | height |

---

## 11. 冲突解决日志

| 冲突点 | AI分析 | 用户决策 |
|--------|--------|----------|
| 暂无冲突 | - | - |

---

## License

MIT License
