<template>
  <div ref="editorContainer" class="w-full h-full"></div>
</template>

<script setup>
import { ref, onMounted, onBeforeUnmount, watch } from 'vue'
import loader from '@monaco-editor/loader'

const props = defineProps({
  modelValue: {
    type: String,
    default: ''
  }
})

const emit = defineEmits(['update:modelValue', 'change'])

const editorContainer = ref(null)
let editor = null
let monaco = null

// 专业排版风格主题 - Adobe Style
const defineCustomTheme = (monacoInstance) => {
  monacoInstance.editor.defineTheme('adobe-light', {
    base: 'vs',
    inherit: true,
    rules: [
      { token: 'tag', foreground: '2563EB' },              // 标签名 - Royal Blue
      { token: 'tag.xml', foreground: '2563EB' },
      { token: 'metatag', foreground: '6B7280' },          // XML 声明 - 中灰
      { token: 'metatag.xml', foreground: '6B7280' },
      { token: 'attribute.name', foreground: '9333EA' },   // 属性名 - 紫色
      { token: 'attribute.name.xml', foreground: '9333EA' },
      { token: 'attribute.value', foreground: '059669' },  // 属性值 - 绿色
      { token: 'attribute.value.xml', foreground: '059669' },
      { token: 'string', foreground: '059669' },           // 字符串 - 绿色
      { token: 'string.xml', foreground: '059669' },
      { token: 'comment', foreground: '9CA3AF' },          // 注释 - 浅灰
      { token: 'comment.xml', foreground: '9CA3AF' },
      { token: 'delimiter', foreground: '6B7280' },        // 分隔符 - 中灰
      { token: 'delimiter.xml', foreground: '6B7280' },
    ],
    colors: {
      'editor.background': '#FFFFFF',
      'editor.foreground': '#333333',
      'editor.lineHighlightBackground': '#F8FAFC',
      'editor.lineHighlightBorder': '#00000000',
      'editorLineNumber.foreground': '#9CA3AF',
      'editorLineNumber.activeForeground': '#333333',
      'editorIndentGuide.background': '#E5E7EB',
      'editorIndentGuide.activeBackground': '#D1D5DB',
      'editorCursor.foreground': '#2563EB',
      'editor.selectionBackground': '#BFDBFE',
      'editor.inactiveSelectionBackground': '#E5E7EB',
      'editorBracketMatch.background': '#BFDBFE',
      'editorBracketMatch.border': '#2563EB',
      'scrollbar.shadow': '#00000000',
      'scrollbarSlider.background': '#B0B0B080',
      'scrollbarSlider.hoverBackground': '#99999980',
      'scrollbarSlider.activeBackground': '#80808080',
    }
  })
}

onMounted(async () => {
  // 配置 Monaco CDN
  loader.config({
    paths: {
      vs: 'https://cdn.jsdelivr.net/npm/monaco-editor@0.45.0/min/vs'
    }
  })

  monaco = await loader.init()
  
  // 定义自定义主题
  defineCustomTheme(monaco)
  
  editor = monaco.editor.create(editorContainer.value, {
    value: props.modelValue,
    language: 'xml',
    theme: 'adobe-light',
    fontSize: 13,
    fontFamily: '"SF Mono", "Monaco", "Inconsolata", "Fira Code", "Source Code Pro", monospace',
    lineNumbers: 'on',
    lineHeight: 20,
    minimap: { enabled: false },
    automaticLayout: true,
    wordWrap: 'on',
    tabSize: 2,
    scrollBeyondLastLine: false,
    renderWhitespace: 'none',
    bracketPairColorization: { enabled: false },
    padding: { top: 16, bottom: 16 },
    smoothScrolling: true,
    cursorBlinking: 'solid',
    cursorStyle: 'line',
    cursorWidth: 2,
    renderLineHighlight: 'line',
    scrollbar: {
      vertical: 'visible',
      horizontal: 'visible',
      useShadows: false,
      verticalScrollbarSize: 10,
      horizontalScrollbarSize: 10,
    },
    overviewRulerBorder: false,
    hideCursorInOverviewRuler: true,
    folding: true,
    foldingHighlight: false,
    guides: {
      indentation: true,
      bracketPairs: false,
    },
    matchBrackets: 'always',
  })

  editor.onDidChangeModelContent(() => {
    const value = editor.getValue()
    emit('update:modelValue', value)
    emit('change', value)
  })
})

watch(() => props.modelValue, (newVal) => {
  if (editor && editor.getValue() !== newVal) {
    editor.setValue(newVal)
  }
})

onBeforeUnmount(() => {
  if (editor) {
    editor.dispose()
  }
})

defineExpose({
  getEditor: () => editor
})
</script>
