/**
 * 路由路径配置
 */
export const ROUTES = {
  // 首页
  HOME: '/',

  // 项目管理
  PROJECT: (id: number) => `/project/${id}`,
  PROJECT_BASIC_INFO: (id: number) => `/project/${id}/basic-info`,
  PROJECT_WORLDVIEW: (id: number) => `/project/${id}/worldview`,
  PROJECT_CHARACTER: (id: number) => `/project/${id}/character`,
  PROJECT_SCENE: (id: number) => `/project/${id}/scene`,
  PROJECT_OUTLINE: (id: number) => `/project/${id}/outline`,
  PROJECT_DETAILED_OUTLINE: (id: number) => `/project/${id}/detailed-outline`,
  PROJECT_CHAPTER: (id: number) => `/project/${id}/chapter`,
  PROJECT_AI_CHAT: (id: number) => `/project/${id}/ai-chat`,
  PROJECT_AI_GENERATOR: (id: number) => `/project/${id}/ai-generator`,
  PROJECT_AI_POLISH: (id: number) => `/project/${id}/ai-polish`,
  PROJECT_SETTINGS: (id: number) => `/project/${id}/settings`,

  // AI功能
  AI_CHAT: '/ai/chat',
  INSPIRATION: '/inspiration',
  ROLE_TEMPLATES: '/role-templates',

  // 历史版本
  VERSION: '/version',

  // 设置
  SETTINGS: '/settings',
} as const;

/**
 * 路由名称配置
 */
export const ROUTE_NAMES = {
  HOME: '首页',
  PROJECT: '项目详情',
  PROJECT_BASIC_INFO: '基础信息',
  PROJECT_WORLDVIEW: '世界观',
  PROJECT_CHARACTER: '角色',
  PROJECT_SCENE: '场景',
  PROJECT_OUTLINE: '大纲',
  PROJECT_DETAILED_OUTLINE: '细纲',
  PROJECT_CHAPTER: '章节',
  PROJECT_AI_CHAT: 'AI对话',
  PROJECT_AI_GENERATOR: 'AI内容生成',
  PROJECT_AI_POLISH: 'AI润色',
  PROJECT_SETTINGS: '项目设置',
  AI_CHAT: 'AI对话',
  INSPIRATION: '灵感生成器',
  ROLE_TEMPLATES: '角色模板',
  VERSION: '历史版本',
  SETTINGS: '设置',
} as const;

/**
 * 菜单项配置
 */
export const MENU_ITEMS = {
  GLOBAL: [
    { id: 'home', label: '首页', path: ROUTES.HOME },
    { id: 'inspiration', label: '灵感生成器', path: ROUTES.INSPIRATION },
    { id: 'ai-chat', label: 'AI对话', path: ROUTES.AI_CHAT },
    { id: 'role-templates', label: '角色模板', path: ROUTES.ROLE_TEMPLATES },
    { id: 'settings', label: '设置', path: ROUTES.SETTINGS },
  ],
  PROJECT: (projectId: number) => [
    { id: 'basic-info', label: '基础信息', path: ROUTES.PROJECT_BASIC_INFO(projectId) },
    { id: 'worldview', label: '世界观', path: ROUTES.PROJECT_WORLDVIEW(projectId) },
    { id: 'character', label: '角色', path: ROUTES.PROJECT_CHARACTER(projectId) },
    { id: 'scene', label: '场景', path: ROUTES.PROJECT_SCENE(projectId) },
    { id: 'outline', label: '大纲', path: ROUTES.PROJECT_OUTLINE(projectId) },
    { id: 'detailed-outline', label: '细纲', path: ROUTES.PROJECT_DETAILED_OUTLINE(projectId) },
    { id: 'chapter', label: '章节', path: ROUTES.PROJECT_CHAPTER(projectId) },
    { id: 'ai-chat', label: 'AI对话', path: ROUTES.PROJECT_AI_CHAT(projectId) },
    { id: 'ai-generator', label: 'AI生成', path: ROUTES.PROJECT_AI_GENERATOR(projectId) },
    { id: 'ai-polish', label: 'AI润色', path: ROUTES.PROJECT_AI_POLISH(projectId) },
    { id: 'project-settings', label: '项目设置', path: ROUTES.PROJECT_SETTINGS(projectId) },
  ],
} as const;

/**
 * 生成器类型选项
 * 用于角色模板筛选和表单选择
 */
export const GENERATOR_TYPES = [
  { value: '', label: '通用' },
  { value: 'inspiration', label: '灵感生成' },
  { value: 'worldview', label: '世界观' },
  { value: 'character', label: '角色' },
  { value: 'scene', label: '场景' },
  { value: 'outline', label: '大纲' },
  { value: 'detailed_outline', label: '细纲' },
  { value: 'chapter', label: '章节' },
] as const;

export type GeneratorType = typeof GENERATOR_TYPES[number]['value'];

export default {
  ROUTES,
  ROUTE_NAMES,
  MENU_ITEMS,
  GENERATOR_TYPES,
};