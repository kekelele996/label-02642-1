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
        <button @click="openSaveDialog" class="btn-toolbar flex items-center gap-1.5">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M8 7H5a2 2 0 00-2 2v9a2 2 0 002 2h14a2 2 0 002-2V9a2 2 0 00-2-2h-3m-1 4l-3 3m0 0l-3-3m3 3V4" />
          </svg>
          <span class="text-tiny">保存为模板</span>
        </button>
        <div class="w-px h-5 bg-white/20"></div>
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
        <div class="flex-1 p-lg overflow-auto">
          <div class="panel-title flex items-center gap-1.5">
            <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M4 5a1 1 0 011-1h14a1 1 0 011 1v2a1 1 0 01-1 1H5a1 1 0 01-1-1V5zM4 13a1 1 0 011-1h6a1 1 0 011 1v6a1 1 0 01-1 1H5a1 1 0 01-1-1v-6zM16 13a1 1 0 011-1h2a1 1 0 011 1v6a1 1 0 01-1 1h-2a1 1 0 01-1-1v-6z" />
            </svg>
            Templates
          </div>

          <div v-for="group in templateGroups" :key="group.category" class="mb-4">
            <div class="text-tiny font-medium text-text-disabled mb-1.5 px-1">
              {{ group.category }}
            </div>
            <div class="space-y-1.5">
              <div
                v-for="template in group.templates"
                :key="template.id"
                class="relative group/template"
              >
                <button
                  @click="loadTemplate(template.id)"
                  class="template-card w-full"
                  :class="{ 'selected': currentTemplate === template.id }"
                >
                  <div class="flex items-start justify-between">
                    <div class="flex-1 min-w-0">
                      <div class="card-title truncate">{{ template.name }}</div>
                      <div class="card-desc truncate">{{ template.description }}</div>
                    </div>
                  </div>
                </button>
                <button
                  v-if="!template.is_preset"
                  @click.stop="deleteTemplate(template.id)"
                  class="absolute right-2 top-1/2 -translate-y-1/2 opacity-0 group-hover/template:opacity-100 transition-opacity"
                  title="删除模板"
                >
                  <svg class="w-4 h-4 text-text-secondary hover:text-status-error" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
                  </svg>
                </button>
              </div>
            </div>
          </div>
        </div>

        <!-- Data Binding Section -->
        <div class="p-lg border-t border-line-divider">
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
    <Transition name="modal">
      <div v-if="showSaveDialog" class="fixed inset-0 z-50 flex items-center justify-center">
        <div class="absolute inset-0 bg-black/50" @click="closeSaveDialog"></div>
        <div class="relative bg-white rounded-lg shadow-xl w-[400px] max-w-[90vw] overflow-hidden">
          <div class="px-6 py-4 border-b border-line-divider">
            <h3 class="text-h2 font-semibold text-text-primary">保存为模板</h3>
          </div>
          <div class="px-6 py-4 space-y-4">
            <div>
              <label class="block text-body font-medium text-text-primary mb-1.5">模板名称</label>
              <input
                v-model="saveForm.name"
                type="text"
                class="input-field"
                placeholder="请输入模板名称"
                @keyup.enter="confirmSave"
              />
            </div>
            <div>
              <label class="block text-body font-medium text-text-primary mb-1.5">模板描述</label>
              <input
                v-model="saveForm.description"
                type="text"
                class="input-field"
                placeholder="请输入模板描述"
              />
            </div>
            <div>
              <label class="block text-body font-medium text-text-primary mb-1.5">分类</label>
              <select v-model="saveForm.category" class="input-field">
                <option value="自定义">自定义</option>
                <option value="报告">报告</option>
                <option value="商务">商务</option>
                <option value="法律">法律</option>
                <option value="个人">个人</option>
                <option value="基础">基础</option>
              </select>
            </div>
          </div>
          <div class="px-6 py-4 border-t border-line-divider flex justify-end gap-2">
            <button @click="closeSaveDialog" class="btn-secondary text-tiny">
              取消
            </button>
            <button @click="confirmSave" :disabled="saving" class="btn-primary text-tiny flex items-center gap-1.5">
              <svg v-if="saving" class="w-4 h-4 animate-spin" fill="none" viewBox="0 0 24 24">
                <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="3"></circle>
                <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"></path>
              </svg>
              {{ saving ? '保存中...' : '保存' }}
            </button>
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
import { ref, computed, onMounted } from 'vue'
import XmlEditor from './components/XmlEditor.vue'
import { api } from './utils/api'

// State
const xmlContent = ref('')
const jsonData = ref('{}')
const templates = ref([])
const currentTemplate = ref('')
const pdfUrl = ref('')
const loading = ref(false)
const validationStatus = ref('')
const xmlEditorRef = ref(null)

const toast = ref({
  show: false,
  message: '',
  type: 'info'
})

// Save dialog state
const showSaveDialog = ref(false)
const saving = ref(false)
const saveForm = ref({
  name: '',
  description: '',
  category: '自定义'
})

// Computed
const templateGroups = computed(() => {
  const groups = {}
  templates.value.forEach(t => {
    const category = t.is_preset ? '预置模板' : (t.category || '自定义')
    if (!groups[category]) {
      groups[category] = []
    }
    groups[category].push(t)
  })
  
  const orderedGroups = []
  if (groups['预置模板']) {
    orderedGroups.push({ category: '预置模板', templates: groups['预置模板'] })
  }
  Object.keys(groups).forEach(key => {
    if (key !== '预置模板') {
      orderedGroups.push({ category: key, templates: groups[key] })
    }
  })
  return orderedGroups
})

// Methods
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
      { id: 'simple-report', name: '简单报告', description: '基础的报告模板', is_preset: true, category: '报告' },
      { id: 'invoice', name: '发票模板', description: '带表格的发票模板', is_preset: true, category: '商务' },
      { id: 'contract', name: '合同模板', description: '标准合同文档模板', is_preset: true, category: '法律' },
      { id: 'resume', name: '简历模板', description: '个人简历模板', is_preset: true, category: '个人' },
      { id: 'blank', name: '空白模板', description: '空白PDF模板', is_preset: true, category: '基础' },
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

const openSaveDialog = () => {
  if (!xmlContent.value.trim()) {
    showToast('XML 内容为空，无法保存', 'error')
    return
  }
  saveForm.value = {
    name: '',
    description: '',
    category: '自定义'
  }
  showSaveDialog.value = true
}

const closeSaveDialog = () => {
  if (!saving.value) {
    showSaveDialog.value = false
  }
}

const confirmSave = async () => {
  if (!saveForm.value.name.trim()) {
    showToast('请输入模板名称', 'error')
    return
  }

  saving.value = true
  try {
    await api.createTemplate({
      name: saveForm.value.name.trim(),
      description: saveForm.value.description.trim(),
      category: saveForm.value.category,
      xml_content: xmlContent.value
    })
    showToast('模板保存成功', 'success')
    showSaveDialog.value = false
    await loadTemplates()
  } catch (error) {
    showToast(error.message || '保存失败', 'error')
  } finally {
    saving.value = false
  }
}

const deleteTemplate = async (templateId) => {
  if (!confirm('确定要删除这个模板吗？')) {
    return
  }
  try {
    await api.deleteTemplate(templateId)
    showToast('模板删除成功', 'success')
    if (currentTemplate.value === templateId) {
      currentTemplate.value = ''
    }
    await loadTemplates()
  } catch (error) {
    showToast(error.message || '删除失败', 'error')
  }
}

// Lifecycle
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

.modal-enter-active,
.modal-leave-active {
  transition: all 0.2s ease-out;
}
.modal-enter-from,
.modal-leave-to {
  opacity: 0;
}
.modal-enter-from .relative,
.modal-leave-to .relative {
  transform: scale(0.95);
}
</style>
