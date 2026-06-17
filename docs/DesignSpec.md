# DesignSpec.md - 视觉设计规范

## 设计风格：专业排版风 (Adobe InDesign / Acrobat Style)

### 设计理念

> **"工作台"哲学**：所有 UI 元素退居幕后，让"纸张"成为唯一的视觉焦点。
> 
> UI 必须是**绝对中性（Neutral）**的，不能有色彩倾向，以免干扰用户对 PDF 颜色的判断。

---

## 1. 色彩系统 (Color Palette)

### 1.1 主色调

| 用途 | 色值 | 说明 |
|------|------|------|
| UI 背景 | `#E5E5E5` | Adobe 经典灰，工具栏/面板 |
| 次级背景 | `#F3F4F6` | 极浅灰，侧边栏/属性面板 |
| 编辑器背景 | `#FFFFFF` | 纯白，XML 代码区 |
| 深色背景 | `#3C3C3C` | 深灰，标题栏/状态栏 |

### 1.2 文字色彩

| 用途 | 色值 | 说明 |
|------|------|------|
| 主文字 | `#333333` | 深灰（非纯黑，减少视觉疲劳）|
| 次级文字 | `#6B7280` | 中灰，描述/提示文字 |
| 禁用文字 | `#9CA3AF` | 浅灰，不可用状态 |
| 反白文字 | `#FFFFFF` | 白色，深色背景上使用 |

### 1.3 功能色彩

| 用途 | 色值 | 说明 |
|------|------|------|
| 选中/高亮 | `#2563EB` | Royal Blue，选中框/标尺线 |
| 悬停状态 | `#3B82F6` | 亮蓝，hover 效果 |
| 成功提示 | `#10B981` | 绿色，验证通过 |
| 错误提示 | `#EF4444` | 红色，验证失败 |
| 警告提示 | `#F59E0B` | 橙色，警告信息 |

### 1.4 结构线

| 用途 | 色值 | 说明 |
|------|------|------|
| 分割线 | `#D1D5DB` | 浅灰，面板分割线 |
| 缩进线 | `#E5E7EB` | 极浅灰，XML 缩进参考线 |
| 边框 | `#D1D5DB` | 浅灰，输入框/卡片边框 |

---

## 2. 字体系统 (Typography)

### 2.1 字体族

```css
/* 界面字体 */
--font-ui: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", 
           "Hiragino Sans GB", "Microsoft YaHei", sans-serif;

/* 代码字体 */
--font-mono: "SF Mono", "Monaco", "Inconsolata", "Fira Code", 
             "Source Code Pro", monospace;
```

### 2.2 字号规范

| 类型 | 大小 | 行高 | 用途 |
|------|------|------|------|
| 标题 H1 | 18px | 1.4 | 页面主标题 |
| 标题 H2 | 14px | 1.4 | 面板标题 |
| 正文 | 13px | 1.5 | 主要内容 |
| 辅助文字 | 12px | 1.4 | 描述/提示 |
| 代码 | 13px | 1.6 | XML 编辑器 |
| 小字 | 11px | 1.3 | 状态栏/标签 |

### 2.3 字重

| 类型 | 字重 | 用途 |
|------|------|------|
| Regular | 400 | 正文内容 |
| Medium | 500 | 面板标题/按钮 |
| Semibold | 600 | 重要标题 |

---

## 3. 间距系统 (Spacing)

### 3.1 基础单位

```
基础单位 = 4px
```

### 3.2 间距规范

| 尺寸 | 值 | 用途 |
|------|------|------|
| xs | 4px | 图标与文字间距 |
| sm | 8px | 紧凑元素间距 |
| md | 12px | 标准元素间距 |
| lg | 16px | 区块间距 |
| xl | 24px | 面板内边距 |
| 2xl | 32px | 大区块分隔 |

---

## 4. 组件规范 (Components)

### 4.1 工具栏 (Toolbar)

```
高度: 48px
背景: #3C3C3C (深灰)
文字: #FFFFFF
边框: none
阴影: 0 1px 3px rgba(0,0,0,0.12)
```

### 4.2 侧边栏 (Sidebar)

```
宽度: 260px
背景: #F3F4F6
边框: 1px solid #D1D5DB (右侧)
内边距: 16px
```

### 4.3 按钮 (Button)

**主按钮**
```
背景: #2563EB
文字: #FFFFFF
边框: none
圆角: 4px
内边距: 8px 16px
hover: #1D4ED8
```

**次级按钮**
```
背景: #E5E5E5
文字: #333333
边框: 1px solid #D1D5DB
圆角: 4px
hover: #D1D5DB
```

**工具栏按钮**
```
背景: transparent
文字: #9CA3AF
边框: none
圆角: 4px
内边距: 8px
hover: rgba(255,255,255,0.1)
active: #2563EB (文字变为白色)
```

### 4.4 输入框 (Input)

```
背景: #FFFFFF
边框: 1px solid #D1D5DB
圆角: 4px
内边距: 8px 12px
focus: border-color #2563EB, box-shadow 0 0 0 2px rgba(37,99,235,0.2)
```

### 4.5 面板标题 (Panel Header)

```
字号: 12px
字重: 600
颜色: #6B7280
文字: 全大写 (TEXT-TRANSFORM: UPPERCASE)
字间距: 0.05em
下边距: 12px
```

### 4.6 模板卡片 (Template Card)

```
背景: #FFFFFF
边框: 1px solid #E5E7EB
圆角: 4px
内边距: 12px
hover: border-color #2563EB, background #F8FAFC
selected: border-color #2563EB, background #EFF6FF
```

---

## 5. 布局规范 (Layout)

### 5.1 整体布局

```
┌─────────────────────────────────────────────────────────────────┐
│  Header (48px) - 深灰背景 #3C3C3C                                │
├──────────┬────────────────────────────────┬─────────────────────┤
│          │                                │                     │
│  Left    │      Editor (Flex-1)           │      Right Panel    │
│  Panel   │      白色背景                   │      预览区          │
│  (260px) │      Monaco Editor              │      (480px)        │
│          │                                │                     │
│  浅灰背景 │                                │      棋盘格背景       │
│  #F3F4F6 │                                │      模拟纸张         │
│          │                                │                     │
├──────────┴────────────────────────────────┴─────────────────────┤
│  Status Bar (24px) - 深灰 #3C3C3C                                │
└─────────────────────────────────────────────────────────────────┘
```

### 5.2 面板分割

- 分割线: `1px solid #D1D5DB`
- 可拖拽区域: `4px` 透明热区

---

## 6. 编辑器配色 (Editor Theme)

### Monaco Editor - Light Professional

```javascript
{
  base: 'vs',
  inherit: true,
  rules: [
    { token: 'tag', foreground: '#2563EB' },           // 标签名 - 蓝色
    { token: 'attribute.name', foreground: '#9333EA' }, // 属性名 - 紫色
    { token: 'attribute.value', foreground: '#059669' },// 属性值 - 绿色
    { token: 'comment', foreground: '#9CA3AF' },        // 注释 - 灰色
    { token: 'string', foreground: '#059669' },         // 字符串 - 绿色
  ],
  colors: {
    'editor.background': '#FFFFFF',
    'editor.foreground': '#333333',
    'editor.lineHighlightBackground': '#F8FAFC',
    'editorLineNumber.foreground': '#9CA3AF',
    'editorLineNumber.activeForeground': '#333333',
    'editorIndentGuide.background': '#E5E7EB',
    'editorCursor.foreground': '#2563EB',
    'editor.selectionBackground': '#BFDBFE',
  }
}
```

---

## 7. 预览区设计 (Preview Area)

### 7.1 棋盘格背景

```css
background-color: #E5E5E5;
background-image: 
  linear-gradient(45deg, #D1D5DB 25%, transparent 25%),
  linear-gradient(-45deg, #D1D5DB 25%, transparent 25%),
  linear-gradient(45deg, transparent 75%, #D1D5DB 75%),
  linear-gradient(-45deg, transparent 75%, #D1D5DB 75%);
background-size: 16px 16px;
background-position: 0 0, 0 8px, 8px -8px, -8px 0px;
```

### 7.2 纸张阴影

```css
box-shadow: 
  0 4px 6px -1px rgba(0, 0, 0, 0.1),
  0 2px 4px -1px rgba(0, 0, 0, 0.06);
```

---

## 8. 交互状态 (Interaction States)

### 8.1 悬停效果

- 按钮: 背景色加深 10%
- 链接: 添加下划线
- 模板卡片: 边框变为高亮色

### 8.2 聚焦效果

```css
outline: none;
box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.3);
```

### 8.3 禁用状态

```css
opacity: 0.5;
cursor: not-allowed;
pointer-events: none;
```

---

## 9. 图标规范 (Iconography)

### 9.1 图标风格

- 类型: 线性图标 (Outline)
- 线宽: 1.5px
- 大小: 16px (工具栏), 20px (主按钮)
- 颜色: 继承父元素颜色

### 9.2 常用图标

| 功能 | 图标 |
|------|------|
| 生成PDF | DocumentArrowDown |
| 校验 | CheckCircle |
| 模板 | RectangleGroup |
| 数据 | CircleStack |
| 下载 | ArrowDownTray |
| 设置 | Cog6Tooth |

---

## 10. 响应式适配 (Responsive)

### 10.1 断点

| 名称 | 宽度 | 布局调整 |
|------|------|----------|
| Desktop | ≥1280px | 三栏布局 |
| Tablet | 768-1279px | 折叠左侧面板 |
| Mobile | <768px | 单栏 + Tab切换 |

---

**状态**：✅ 设计规范已定义
**下一步**：应用设计规范到前端代码
