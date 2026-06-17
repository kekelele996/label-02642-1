/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // Adobe 专业排版风格色彩系统
        neutral: {
          'ui': '#E5E5E5',        // Adobe 经典灰 - 工具栏/面板
          'panel': '#F3F4F6',     // 极浅灰 - 侧边栏
          'editor': '#FFFFFF',   // 纯白 - 编辑器
          'dark': '#3C3C3C',     // 深灰 - 标题栏/状态栏
        },
        text: {
          'primary': '#333333',   // 深灰（非纯黑）
          'secondary': '#6B7280', // 中灰
          'disabled': '#9CA3AF',  // 浅灰
          'inverse': '#FFFFFF',   // 反白
        },
        accent: {
          DEFAULT: '#2563EB',     // Royal Blue - 选中/高亮
          'hover': '#1D4ED8',     // 深蓝 - hover
          'light': '#3B82F6',     // 亮蓝
          'bg': '#EFF6FF',        // 极浅蓝背景
          'ring': 'rgba(37, 99, 235, 0.3)', // 聚焦环
        },
        status: {
          'success': '#10B981',
          'error': '#EF4444',
          'warning': '#F59E0B',
        },
        line: {
          'divider': '#D1D5DB',   // 分割线
          'indent': '#E5E7EB',    // 缩进线
        }
      },
      fontFamily: {
        ui: ['-apple-system', 'BlinkMacSystemFont', 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', 'sans-serif'],
        mono: ['SF Mono', 'Monaco', 'Inconsolata', 'Fira Code', 'Source Code Pro', 'monospace'],
      },
      fontSize: {
        'h1': ['18px', { lineHeight: '1.4', fontWeight: '600' }],
        'h2': ['14px', { lineHeight: '1.4', fontWeight: '600' }],
        'body': ['13px', { lineHeight: '1.5' }],
        'helper': ['12px', { lineHeight: '1.4' }],
        'code': ['13px', { lineHeight: '1.6' }],
        'tiny': ['11px', { lineHeight: '1.3' }],
      },
      spacing: {
        'xs': '4px',
        'sm': '8px',
        'md': '12px',
        'lg': '16px',
        'xl': '24px',
        '2xl': '32px',
      },
      boxShadow: {
        'toolbar': '0 1px 3px rgba(0,0,0,0.12)',
        'paper': '0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)',
        'focus': '0 0 0 2px rgba(37, 99, 235, 0.3)',
      }
    },
  },
  plugins: [],
}
