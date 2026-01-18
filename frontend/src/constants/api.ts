/**
 * API基础URL
 */
export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

/**
 * API端点配置
 */
export const API_ENDPOINTS = {
  // 项目管理
  PROJECTS: '/projects',
  PROJECT: (id: number) => `/projects/${id}`,

  // 世界观管理
  WORLDVIEWS: (projectId: number) => `/projects/${projectId}/worldviews`,
  WORLDVIEW: (id: number) => `/worldviews/${id}`,

  // 场景管理
  SCENES: (projectId: number) => `/projects/${projectId}/scenes`,
  SCENE: (id: number) => `/scenes/${id}`,

  // 角色管理
  CHARACTERS: (projectId: number) => `/projects/${projectId}/characters`,
  CHARACTER: (id: number) => `/characters/${id}`,

  // 大纲管理
  OUTLINES: (projectId: number) => `/projects/${projectId}/outlines`,
  OUTLINE: (id: number) => `/outlines/${id}`,

  // 细纲管理
  DETAILED_OUTLINES: (projectId: number) => `/projects/${projectId}/detailed-outlines`,
  DETAILED_OUTLINE: (id: number) => `/detailed-outlines/${id}`,

  // 章节管理
  CHAPTERS: (projectId: number) => `/projects/${projectId}/chapters`,
  CHAPTER: (id: number) => `/chapters/${id}`,

  // AI功能
  AI_CHAT_SESSIONS: '/ai/chat-sessions',
  AI_CHAT_SESSION: (id: number) => `/ai/chat-sessions/${id}`,
  AI_CHAT_MESSAGES: (sessionId: number) => `/ai/chat-sessions/${sessionId}/messages`,
  AI_CHAT_STREAM: '/ai/chat-stream',
  AI_INSPIRATION: '/ai/inspiration-generator',

  // AI生成
  AI_GENERATE_WORLDVIEW: (projectId: number) => `/ai/worldview-generator`,
  AI_GENERATE_CHARACTER: (projectId: number) => `/ai/character-generator`,
  AI_GENERATE_OUTLINE: (projectId: number) => `/ai/outline-generator`,
  AI_GENERATE_DETAILED_OUTLINE: (projectId: number) => `/ai/detailed-outline-generator`,
  AI_GENERATE_CHAPTER: (projectId: number) => `/ai/chapter-generator`,
  AI_GENERATE_CHAPTER_STREAM: (projectId: number) => `/ai/chapter-generator-stream`,
  AI_POLISH: '/ai/polish',

  // AI配置
  AI_CONFIGS: '/ai/api-configs',
  AI_CONFIG: (id: number) => `/ai/api-configs/${id}`,
  AI_CONFIG_MODELS: (id: number) => `/ai/api-configs/${id}/models`,
  AI_TEMPLATES: '/ai/chat-templates',
  AI_TEMPLATE: (id: number) => `/ai/chat-templates/${id}`,
} as const;

/**
 * 请求超时时间（毫秒）
 */
export const REQUEST_TIMEOUT = 30000;

/**
 * 分页默认配置
 */
export const PAGINATION_DEFAULTS = {
  page: 1,
  page_size: 20,
  max_page_size: 100,
} as const;

export default {
  API_BASE_URL,
  API_ENDPOINTS,
  REQUEST_TIMEOUT,
  PAGINATION_DEFAULTS,
};