/**
 * 灵感相关类型定义
 */

/**
 * 灵感接口
 */
export interface Inspiration {
  id: number;
  title: string;
  content: string;
  keywords?: string[];
  style?: string;
  custom_prompt?: string;
  api_config_id?: number;
  model_name?: string;
  is_favorite: boolean;
  created_at: string;
  updated_at: string;
}

/**
 * 创建灵感参数
 */
export interface CreateInspirationParams {
  api_config_id: number;
  custom_prompt: string;
  count?: number;
  model_name?: string;
  keywords?: string[];
  style?: string;
  title?: string;
}

/**
 * 更新灵感参数
 */
export interface UpdateInspirationParams {
  title?: string;
  content?: string;
  keywords?: string[];
  style?: string;
}

/**
 * 灵感查询参数
 */
export interface InspirationQueryParams {
  page?: number;
  page_size?: number;
  sort_by?: string;
  sort_order?: 'asc' | 'desc';
  is_favorite?: boolean;
  style?: string;
  keyword?: string;
}

/**
 * 灵感列表响应
 */
export interface InspirationListResponse {
  items: Inspiration[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

/**
 * 预设风格配置
 */
export interface PresetStyle {
  name: string;
  color: string;
  icon: string;
}

/**
 * 预设风格列表
 */
export const PRESET_STYLES: PresetStyle[] = [
  { name: '创意', color: 'from-purple-500 to-pink-500', icon: '💡' },
  { name: '悬疑', color: 'from-blue-500 to-cyan-500', icon: '🔍' },
  { name: '浪漫', color: 'from-red-500 to-pink-500', icon: '💕' },
  { name: '科幻', color: 'from-indigo-500 to-purple-500', icon: '🚀' },
  { name: '奇幻', color: 'from-emerald-500 to-teal-500', icon: '🌟' },
  { name: '现实', color: 'from-gray-500 to-slate-500', icon: '🏙️' },
  { name: '历史', color: 'from-amber-500 to-orange-500', icon: '📜' },
  { name: '搞笑', color: 'from-yellow-500 to-orange-500', icon: '😄' },
  { name: '恐怖', color: 'from-gray-700 to-gray-900', icon: '👻' },
  { name: '热血', color: 'from-red-600 to-orange-500', icon: '🔥' },
];
