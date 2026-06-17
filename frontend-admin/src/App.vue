<template>
  <div class="h-screen flex flex-col bg-neutral-ui">
    <!-- Header / Toolbar -->
    <header class="toolbar justify-between">
      <div class="flex items-center gap-3">
        <div class="flex items-center gap-2">
          <svg class="w-6 h-6 text-text-inverse" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
          </svg>
          <span class="text-text-inverse font-semibold text-h2">PDF XML Generator</span>
        </div>
        <span class="text-text-disabled text-tiny">v1.0.0</span>
      </div>
      
      <div class="flex items-center gap-2">
        <button @click="validateXml" class="btn-toolbar flex items-center gap-1.5">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
          <span class="text-tiny">校验 XML</span>
        </button>
        <div class="w-px h-5 bg-white/20"></div>
        <button @click="generatePdf" :disabled="loading" class="btn-primary flex items-center gap-1.5 text-tiny">
          <svg v-if="!loading" class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M14.752 11.168l-3.197-2.132A1 1 0 0010 9.87v4.263a1 1 0 001.555.832l3.197-2.132a1 1 0 000-1.664z" />
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
          <svg v-else class="w-4 h-4 animate-spin" fill="none" viewBox="0 0 24 24">
            <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="3"></circle>
            <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"></path>
          </svg>
          {{ loading ? '生成中...' : '生成 PDF' }}
        </button>
      </div>
    </header>

    <!-- Main Content -->
    <main class="flex-1 flex overflow-hidden">
      <!-- Left Panel - Templates & Data -->
      <aside class="w-[260px] side-panel flex flex-col overflow-hidden">
        <!-- Templates Section -->
        <div class="p-lg border-b border-line-divider">
          <div class="panel-title flex items-center justify-between">
            <span class="flex items-center gap-1.5">
              <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M4 5a1 1 0 011-1h14a1 1 0 011 1v2a1 1 0 01-1 1H5a1 1 0 01-1-1V5zM4 13a1 1 0 011-1h6a1 1 0 011 1v6a1 1 0 01-1 1H5a1 1 0 01-1-1v-6zM16 13a1 1 0 011-1h2a1 1 0 011 1v6a1 1 0 01-1 1h-2a1 1 0 01-1-1v-6z" />
              </svg>
              Templates
            </span>
            <button @click="openSaveDialog" class="save-template-btn" title="保存为模板">
              <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M12 4v16m8-8H4" />
              </svg>
            </button>
          </div>
          <div class="space-y-1.5">
            <button
              v-for="template in templates"
              :key="template.id"
              @click="loadTemplate(template.id)"
              class="template-card"
              :class="{ 'selected': currentTemplate === template.id }"
            >
              <div class="flex items-center justify-between">
                <div class="card-title">{{ template.name }}</div>
                <div class="flex items-center gap-1">
                  <span v-if="template.is_custom" class="custom-badge">自定义</span>
                  <button
                    v-if="template.is_custom"
                    @click.stop="deleteCustomTemplate(template.id)"
                    class="delete-btn"
                    title="删除模板"
                  >
                    <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
                    </svg>
                  </button>
                </div>
              </div>
              <div class="card-desc">{{ template.description }}</div>
            </button>
          </div>
        </div>

        <!-- Data Binding Section -->
        <div class="flex-1 p-lg overflow-auto">
          <div class="panel-title flex items-center gap-1.5">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M4 7v10c0 2.21 3.582 4 8 4s8-1.79 8-4V7M4 7c0 2.21 3.582 4 8 4s8-1.79 8-4M4 7c0-2.21 3.582-4 8-4s8 1.79 8 4" />
            </svg>
            Data Binding
          </div>
          <textarea
            v-model="jsonData"
            placeholder='{ "key": "value" }'
            class="input-field font-mono text-code h-36 resize-none"
          ></textarea>
          <p class="text-tiny text-text-secondary mt-2">
            使用 <code class="bg-neutral-ui px-1 rounded">{key}</code> 在 XML 中引用变量
          </p>
        </div>
      </aside>

      <!-- Center - XML Editor -->
      <div class="flex-1 flex flex-col border-r border-line-divider">
        <div class="editor-header">
          <span class="flex items-center gap-1.5">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M10 20l4-16m4 4l4 4-4 4M6 16l-4-4 4-4" />
            </svg>
            XML Editor
          </span>
          <div class="flex items-center gap-2">
            <span 
              v-if="validationStatus" 
              class="validation-badge"
              :class="validationStatus === 'valid' ? 'valid' : 'invalid'"
            >
              {{ validationStatus === 'valid' ? '✓ Valid' : '✗ Invalid' }}
            </span>
          </div>
        </div>
        <div class="flex-1 relative bg-neutral-editor">
          <XmlEditor ref="xmlEditorRef" v-model="xmlContent" @change="onXmlChange" />
        </div>
      </div>

      <!-- Right Panel - Preview -->
      <div class="w-[480px] flex flex-col bg-neutral-ui">
        <div class="editor-header">
          <span class="flex items-center gap-1.5">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z" />
            </svg>
            Preview
          </span>
          <button 
            v-if="pdfUrl" 
            @click="downloadPdf" 
            class="text-accent hover:text-accent-hover text-tiny font-medium flex items-center gap-1"
          >
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
            </svg>
            Download
          </button>
        </div>
        <div class="flex-1 preview-area overflow-auto p-lg">
          <div v-if="pdfUrl" class="bg-white paper-shadow mx-auto fade-in">
            <iframe :src="pdfUrl" class="w-full min-h-[700px]" frameborder="0"></iframe>
          </div>
          <div v-else class="h-full flex items-center justify-center">
            <div class="text-center text-text-secondary">
              <svg class="w-16 h-16 mx-auto mb-4 opacity-30" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
              </svg>
              <p class="text-body">点击 "生成 PDF" 预览结果</p>
            </div>
          </div>
        </div>
      </div>
    </main>

    <!-- Status Bar -->
    <footer class="status-bar justify-between">
      <div class="flex items-center gap-4">
        <span>Ready</span>
        <span class="text-text-disabled">|</span>
        <span class="text-text-disabled">UTF-8</span>
      </div>
      <div class="flex items-center gap-4">
        <span v-if="currentTemplate" class="text-text-disabled">
          Template: {{ currentTemplate }}
        </span>
        <span class="text-text-disabled">XML</span>
      </div>
    </footer>

    <!-- Save Template Dialog -->
    <Transition name="dialog">
      <div v-if="showSaveDialog" class="dialog-overlay" @click.self="showSaveDialog = false">
        <div class="dialog-box">
          <div class="dialog-title">保存为模板</div>
          <div class="dialog-body">
            <label class="dialog-label">模板名称 <span class="text-status-error">*</span></label>
            <input
              v-model="newTemplateName"
              class="input-field"
              placeholder="输入模板名称"
              @keyup.enter="saveAsTemplate"
            />
            <label class="dialog-label mt-3">模板描述</label>
            <input
              v-model="newTemplateDesc"
              class="input-field"
              placeholder="输入模板描述（可选）"
              @keyup.enter="saveAsTemplate"
            />
          </div>
          <div class="dialog-footer">
            <button @click="showSaveDialog = false" class="btn-secondary text-tiny">取消</button>
            <button @click="saveAsTemplate" class="btn-primary text-tiny">保存</button>
          </div>
        </div>
      </div>
    </Transition>

    <!-- Toast Message -->
    <Transition name="toast">
      <div 
        v-if="toast.show" 
        class="fixed bottom-12 right-4 toast"
        :class="{
          'toast-success': toast.type === 'success',
          'toast-error': toast.type === 'error',
          'toast-info': toast.type === 'info'
        }"
      >
        <svg v-if="toast.type === 'success'" class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7" />
        </svg>
        <svg v-else-if="toast.type === 'error'" class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
        </svg>
        <svg v-else class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
        </svg>
        {{ toast.message }}
      </div>
    </Transition>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import XmlEditor from './components/XmlEditor.vue'
import { api } from './utils/api'

const xmlContent = ref('')
const jsonData = ref('{}')
const templates = ref([])
const currentTemplate = ref('')
const pdfUrl = ref('')
const loading = ref(false)
const validationStatus = ref('')
const xmlEditorRef = ref(null)

const showSaveDialog = ref(false)
const newTemplateName = ref('')
const newTemplateDesc = ref('')

const toast = ref({
  show: false,
  message: '',
  type: 'info'
})

const showToast = (message, type = 'info') => {
  toast.value = { show: true, message, type }
  setTimeout(() => {
    toast.value.show = false
  }, 3000)
}

const loadTemplates = async () => {
  try {
    const data = await api.getTemplates()
    templates.value = data
  } catch (error) {
    console.error('Failed to load templates:', error)
    templates.value = [
      { id: 'simple-report', name: '简单报告', description: '基础的报告模板', is_custom: false },
      { id: 'invoice', name: '发票模板', description: '带表格的发票模板', is_custom: false },
      { id: 'contract', name: '合同模板', description: '标准合同文档模板', is_custom: false },
      { id: 'resume', name: '简历模板', description: '个人简历模板', is_custom: false },
      { id: 'blank', name: '空白模板', description: '空白PDF模板', is_custom: false },
    ]
  }
}

const loadTemplate = async (templateId) => {
  try {
    const template = await api.getTemplate(templateId)
    xmlContent.value = template.xml_content
    currentTemplate.value = templateId
    validationStatus.value = ''
    showToast(`已加载模板: ${template.name}`, 'success')
  } catch (error) {
    console.error('Failed to load template:', error)
    xmlContent.value = getDefaultXml(templateId)
    currentTemplate.value = templateId
  }
}

const getDefaultXml = (templateId) => {
  const defaults = {
    'simple-report': `<?xml version="1.0" encoding="UTF-8"?>
<pdf>
  <page size="A4" orientation="portrait" margin="2cm">
    <title level="1" align="center" color="#333333">报告标题</title>
    <spacer height="20"/>
    <paragraph font-size="12" line-height="1.8" align="justify">
      这是报告的正文内容。您可以在这里添加详细的描述和说明。
    </paragraph>
  </page>
</pdf>`,
    'blank': `<?xml version="1.0" encoding="UTF-8"?>
<pdf>
  <page size="A4" orientation="portrait" margin="2cm">
    <title level="1" align="center">标题</title>
    <paragraph>正文内容</paragraph>
  </page>
</pdf>`
  }
  return defaults[templateId] || defaults['blank']
}

const openSaveDialog = () => {
  if (!xmlContent.value.trim()) {
    showToast('请先输入 XML 内容', 'error')
    return
  }
  newTemplateName.value = ''
  newTemplateDesc.value = ''
  showSaveDialog.value = true
}

const saveAsTemplate = async () => {
  const name = newTemplateName.value.trim()
  if (!name) {
    showToast('请输入模板名称', 'error')
    return
  }
  try {
    const tpl = await api.saveTemplate(name, newTemplateDesc.value.trim(), xmlContent.value)
    showSaveDialog.value = false
    currentTemplate.value = tpl.id
    await loadTemplates()
    showToast(`模板 "${name}" 已保存`, 'success')
  } catch (error) {
    showToast(error.message || '保存模板失败', 'error')
  }
}

const deleteCustomTemplate = async (templateId) => {
  try {
    await api.deleteTemplate(templateId)
    if (currentTemplate.value === templateId) {
      currentTemplate.value = ''
    }
    await loadTemplates()
    showToast('模板已删除', 'info')
  } catch (error) {
    showToast(error.message || '删除模板失败', 'error')
  }
}

const validateXml = async () => {
  try {
    const result = await api.validate(xmlContent.value)
    validationStatus.value = result.valid ? 'valid' : 'invalid'
    if (result.valid) {
      showToast('XML 格式验证通过', 'success')
    } else {
      showToast(result.errors.join(', ') || '格式错误', 'error')
    }
  } catch (error) {
    validationStatus.value = 'invalid'
    showToast('验证请求失败', 'error')
  }
}

const generatePdf = async () => {
  if (!xmlContent.value.trim()) {
    showToast('请输入 XML 内容', 'error')
    return
  }

  loading.value = true
  try {
    let data = {}
    try {
      data = JSON.parse(jsonData.value)
    } catch (e) {
      // Ignore JSON parse error
    }

    const blob = await api.generate(xmlContent.value, data)
    
    if (pdfUrl.value) {
      URL.revokeObjectURL(pdfUrl.value)
    }
    
    pdfUrl.value = URL.createObjectURL(blob)
    showToast('PDF 生成成功', 'success')
  } catch (error) {
    console.error('Failed to generate PDF:', error)
    showToast(error.message || 'PDF 生成失败', 'error')
  } finally {
    loading.value = false
  }
}

const downloadPdf = () => {
  if (pdfUrl.value) {
    const a = document.createElement('a')
    a.href = pdfUrl.value
    a.download = 'generated.pdf'
    a.click()
  }
}

const onXmlChange = () => {
  validationStatus.value = ''
}

onMounted(() => {
  loadTemplates()
  loadTemplate('simple-report')
})
</script>

<style>
.toast-enter-active,
.toast-leave-active {
  transition: all 0.2s ease-out;
}
.toast-enter-from,
.toast-leave-to {
  opacity: 0;
  transform: translateY(10px);
}

.dialog-enter-active,
.dialog-leave-active {
  transition: all 0.15s ease-out;
}
.dialog-enter-from,
.dialog-leave-to {
  opacity: 0;
}
.dialog-enter-from .dialog-box,
.dialog-leave-to .dialog-box {
  transform: scale(0.95);
}

.dialog-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.4);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 50;
}

.dialog-box {
  background: white;
  border-radius: 6px;
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.1);
  width: 360px;
  overflow: hidden;
}

.dialog-title {
  padding: 16px 20px 0;
  font-size: 14px;
  font-weight: 600;
  color: #333333;
}

.dialog-body {
  padding: 16px 20px;
}

.dialog-label {
  display: block;
  font-size: 12px;
  font-weight: 500;
  color: #6B7280;
  margin-bottom: 6px;
}

.dialog-footer {
  padding: 12px 20px;
  display: flex;
  justify-content: flex-end;
  gap: 8px;
  border-top: 1px solid #E5E7EB;
}

.save-template-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 22px;
  height: 22px;
  border-radius: 3px;
  color: #6B7280;
  transition: all 0.15s;
}
.save-template-btn:hover {
  background: rgba(37, 99, 235, 0.1);
  color: #2563EB;
}

.custom-badge {
  font-size: 10px;
  font-weight: 500;
  color: #2563EB;
  background: #EFF6FF;
  padding: 1px 5px;
  border-radius: 3px;
  line-height: 1.4;
}

.delete-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 18px;
  height: 18px;
  border-radius: 3px;
  color: #9CA3AF;
  transition: all 0.15s;
}
.delete-btn:hover {
  background: rgba(239, 68, 68, 0.1);
  color: #EF4444;
}
</style>
