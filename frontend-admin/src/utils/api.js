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
  async getTemplates() {
    return client.get('/templates')
  },

  async getTemplate(id) {
    return client.get(`/templates/${id}`)
  },

  async saveTemplate(name, description, xmlContent) {
    return client.post('/templates', { name, description, xml_content: xmlContent })
  },

  async deleteTemplate(id) {
    return client.delete(`/templates/${id}`)
  },

  async validate(xmlContent) {
    return client.post('/validate', { xml_content: xmlContent })
  },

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
