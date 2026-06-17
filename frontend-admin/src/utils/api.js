/**
 * API Client
 */
import axios from 'axios'

const client = axios.create({
  baseURL: '/api',
  timeout: 30000,
})

// 响应拦截器
client.interceptors.response.use(
  response => response.data,
  error => {
    const message = error.response?.data?.detail || error.message || '请求失败'
    return Promise.reject(new Error(message))
  }
)

export const api = {
  /**
   * 获取模板列表
   */
  async getTemplates() {
    return client.get('/templates')
  },

  /**
   * 获取模板详情
   */
  async getTemplate(id) {
    return client.get(`/templates/${id}`)
  },

  /**
   * 保存自定义模板
   */
  async saveTemplate(params) {
    return client.post('/templates', {
      name: params.name,
      description: params.description || '',
      category: params.category || '自定义',
      xml_content: params.xml_content,
      template_id: params.template_id || undefined,
    })
  },

  /**
   * 删除自定义模板
   */
  async deleteTemplate(id) {
    return client.delete(`/templates/${id}`)
  },

  /**
   * 校验XML
   */
  async validate(xmlContent) {
    return client.post('/validate', { xml_content: xmlContent })
  },

  /**
   * 生成PDF
   */
  async generate(xmlContent, data = {}) {
    const response = await axios.post('/api/generate', {
      xml_content: xmlContent,
      data: data
    }, {
      responseType: 'blob',
      timeout: 30000,
    })
    return response.data
  }
}

export default api
