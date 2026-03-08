/**
 * 角色模板相关类型定义
 * 支持版本历史管理和系统模板保护
 */

/**
 * 角色模板接口
 */
export interface RoleTemplate {
  id: number;
  name: string;
  description?: string;
  system_prompt: string;
  default_for?: string;
  template_key?: string;
  version: number;
  is_current: boolean;
  is_system: boolean;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

/**
 * 角色模板版本信息（简化版，用于版本列表）
 */
export interface RoleTemplateVersion {
  id: number;
  version: number;
  name: string;
  system_prompt: string;
  is_current: boolean;
  created_at: string;
  updated_at: string;
}

/**
 * 创建角色模板请求参数
 */
export interface CreateRoleTemplateParams {
  name: string;
  description?: string;
  system_prompt: string;
  is_active?: boolean;
}

/**
 * 更新角色模板请求参数
 */
export interface UpdateRoleTemplateParams {
  name?: string;
  description?: string;
  system_prompt?: string;
  default_for?: string;
  is_active?: boolean;
}

/**
 * 角色模板列表查询参数
 */
export interface QueryRoleTemplateParams {
  page?: number;
  page_size?: number;
  sort_by?: string;
  sort_order?: 'asc' | 'desc';
  name?: string;
  default_for?: string;
  is_active?: boolean;
  is_system?: boolean;
}

/**
 * 角色模板列表响应
 */
export interface RoleTemplateListResponse {
  items: RoleTemplate[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

/**
 * 角色模板版本列表响应
 */
export interface RoleTemplateVersionListResponse {
  template_key: string;
  current_version: number;
  versions: RoleTemplateVersion[];
}

/**
 * 生成器类型选项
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