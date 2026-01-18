/**
 * 主题类型
 */
export type Theme = 'light' | 'dark';

/**
 * 主题配置
 */
export const THEME_CONFIG = {
  light: {
    background: '#ffffff',
    foreground: '#0f172a',
    card: '#ffffff',
    'card-foreground': '#0f172a',
    primary: '#3b82f6',
    'primary-foreground': '#ffffff',
    secondary: '#64748b',
    'secondary-foreground': '#ffffff',
    muted: '#f1f5f9',
    'muted-foreground': '#64748b',
    accent: '#f1f5f9',
    'accent-foreground': '#0f172a',
    border: '#e2e8f0',
    input: '#e2e8f0',
    ring: '#3b82f6',
  },
  dark: {
    background: '#0f172a',
    foreground: '#f8fafc',
    card: '#1e293b',
    'card-foreground': '#f8fafc',
    primary: '#3b82f6',
    'primary-foreground': '#ffffff',
    secondary: '#64748b',
    'secondary-foreground': '#ffffff',
    muted: '#1e293b',
    'muted-foreground': '#94a3b8',
    accent: '#1e293b',
    'accent-foreground': '#f8fafc',
    border: '#334155',
    input: '#334155',
    ring: '#3b82f6',
  },
} as const;

/**
 * 字体配置
 */
export const FONT_CONFIG = {
  family: {
    sans: ['PingFang SC', 'Microsoft YaHei', 'Heiti SC', 'Inter', '-apple-system', 'BlinkMacSystemFont', 'Segoe UI', 'sans-serif'],
    mono: ['Menlo', 'Monaco', 'Consolas', 'Courier New', 'monospace'],
  },
  size: {
    xs: '0.75rem',
    sm: '0.875rem',
    base: '1rem',
    lg: '1.125rem',
    xl: '1.25rem',
    '2xl': '1.5rem',
    '3xl': '1.875rem',
    '4xl': '2.25rem',
  },
} as const;

/**
 * 间距配置
 */
export const SPACING_CONFIG = {
  xs: '0.25rem',
  sm: '0.5rem',
  md: '1rem',
  lg: '1.5rem',
  xl: '2rem',
  '2xl': '3rem',
  '3xl': '4rem',
} as const;

/**
 * 圆角配置
 */
export const RADIUS_CONFIG = {
  none: '0',
  sm: '0.25rem',
  md: '0.5rem',
  lg: '0.75rem',
  xl: '1rem',
  '2xl': '1.5rem',
  full: '9999px',
} as const;

/**
 * 阴影配置
 */
export const SHADOW_CONFIG = {
  sm: '0 1px 2px 0 rgb(0 0 0 / 0.05)',
  md: '0 4px 6px -1px rgb(0 0 0 / 0.1)',
  lg: '0 10px 15px -3px rgb(0 0 0 / 0.1)',
  xl: '0 20px 25px -5px rgb(0 0 0 / 0.1)',
} as const;

/**
 * 动画配置
 */
export const ANIMATION_CONFIG = {
  duration: {
    fast: '150ms',
    base: '200ms',
    slow: '300ms',
  },
  easing: {
    linear: 'linear',
    ease: 'ease',
    'ease-in': 'ease-in',
    'ease-out': 'ease-out',
    'ease-in-out': 'ease-in-out',
  },
} as const;

/**
 * 断点配置
 */
export const BREAKPOINT_CONFIG = {
  sm: '640px',
  md: '768px',
  lg: '1024px',
  xl: '1280px',
  '2xl': '1536px',
} as const;

export default {
  THEME_CONFIG,
  FONT_CONFIG,
  SPACING_CONFIG,
  RADIUS_CONFIG,
  SHADOW_CONFIG,
  ANIMATION_CONFIG,
  BREAKPOINT_CONFIG,
};