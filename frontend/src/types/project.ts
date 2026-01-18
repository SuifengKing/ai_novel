/**
 * 项目相关类型定义
 */

/**
 * 项目数据接口
 */
export interface Project {
  id: number;
  name: string;
  theme: string;
  genre: string;
  description: string;
  created_at: string;
  updated_at: string;
}

/**
 * 创建项目数据接口
 */
export interface CreateProjectData {
  name: string;
  theme?: string;
  genre?: string;
  description?: string;
}

/**
 * 更新项目数据接口
 */
export interface UpdateProjectData {
  name?: string;
  theme?: string;
  genre?: string;
  description?: string;
}

/**
 * 查询参数接口
 */
export interface QueryParams {
  page?: number;
  page_size?: number;
  sort_by?: string;
  sort_order?: 'asc' | 'desc';
  search?: string;
  genre?: string;
}

/**
 * 分页响应接口
 */
export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}