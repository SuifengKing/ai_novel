/**
 * API基础URL
 */
export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

/**
 * API端点配置
 */
export const API_ENDPOINTS = {
  // 项目管理
  PROJECTS: '/api/v1/projects',
  PROJECT: (id: number) => `/api/v1/projects/${id}`,

  // 世界观管理
  WORLDVIEWS: (projectId: number) => `/api/v1/projects/${projectId}/worldviews`,
  WORLDVIEW: (id: number) => `/api/v1/worldviews/${id}`,

  // 场景管理
  SCENES: (projectId: number) => `/api/v1/projects/${projectId}/scenes`,
  SCENE: (id: number) => `/api/v1/scenes/${id}`,

  // 角色管理
  CHARACTERS: (projectId: number) => `/api/v1/projects/${projectId}/characters`,
  CHARACTER: (id: number) => `/api/v1/characters/${id}`,

  // 大纲管理
  OUTLINES: (projectId: number) => `/api/v1/projects/${projectId}/outlines`,
  OUTLINE: (id: number) => `/api/v1/outlines/${id}`,

  // 细纲管理
  DETAILED_OUTLINES: (projectId: number) => `/api/v1/projects/${projectId}/detailed-outlines`,
  DETAILED_OUTLINE: (id: number) => `/api/v1/detailed-outlines/${id}`,

  // 章节管理
  CHAPTERS: (projectId: number) => `/api/v1/projects/${projectId}/chapters`,
  CHAPTER: (id: number) => `/api/v1/chapters/${id}`,

  // AI功能
  AI_CHAT_SESSIONS: '/api/v1/ai/chat/sessions',
  AI_CHAT_SESSION: (id: number) => `/api/v1/ai/chat/sessions/${id}`,
  AI_CHAT_MESSAGES: (sessionId: number) => `/api/v1/ai/chat/${sessionId}/messages`,
  AI_CHAT_STREAM: '/api/v1/ai/chat/stream',
  AI_INSPIRATION: '/api/v1/ai/inspiration',

  // AI生成
  AI_GENERATE_WORLDVIEW: (projectId: number) => `/api/v1/projects/${projectId}/ai/generate/worldview`,
  AI_GENERATE_CHARACTER: (projectId: number) => `/api/v1/projects/${projectId}/ai/generate/character`,
  AI_GENERATE_OUTLINE: (projectId: number) => `/api/v1/projects/${projectId}/ai/generate/outline`,
  AI_GENERATE_DETAILED_OUTLINE: (projectId: number) => `/api/v1/projects/${projectId}/ai/generate/detailed-outline`,
  AI_GENERATE_CHAPTER: (projectId: number) => `/api/v1/projects/${projectId}/ai/generate/chapter`,
  AI_GENERATE_CHAPTER_STREAM: (projectId: number) => `/api/v1/projects/${projectId}/ai/generate/chapter/stream`,
  AI_POLISH: '/api/v1/ai/polish',

  // AI配置
  AI_CONFIGS: '/api/v1/ai/configs',
  AI_CONFIG: (id: number) => `/api/v1/ai/configs/${id}`,
  AI_CONFIG_MODELS: (id: number) => `/api/v1/ai/configs/${id}/models`,
  AI_TEMPLATES: '/api/v1/ai/templates',
  AI_TEMPLATE: (id: number) => `/api/v1/ai/templates/${id}`,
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