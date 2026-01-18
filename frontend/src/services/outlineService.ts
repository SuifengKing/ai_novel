import api from './api';
import type { Outline, CreateOutlineData, UpdateOutlineData } from '@/types';

/**
 * API响应类型
 */
interface ApiResponse<T> {
  code: number;
  message: string;
  data: T;
}

/**
 * 大纲列表响应类型
 */
interface OutlineListResponse {
  items: Outline[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

/**
 * 大纲服务
 */
export const outlineService = {
  /**
   * 获取大纲列表
   */
  async getOutlines(projectId: number): Promise<Outline[]> {
    const response = await api.get<ApiResponse<OutlineListResponse>>(
      `/api/v1/projects/${projectId}/outlines`
    );
    return response.data.items;
  },

  /**
   * 获取大纲详情
   */
  async getOutline(id: number): Promise<Outline> {
    const response = await api.get<ApiResponse<Outline>>(`/api/v1/outlines/${id}`);
    return response.data;
  },

  /**
   * 创建大纲
   */
  async createOutline(projectId: number, data: CreateOutlineData): Promise<Outline> {
    const response = await api.post<ApiResponse<Outline>>(
      `/api/v1/projects/${projectId}/outlines`,
      data
    );
    return response.data;
  },

  /**
   * 更新大纲
   */
  async updateOutline(id: number, data: UpdateOutlineData): Promise<Outline> {
    const response = await api.put<ApiResponse<Outline>>(
      `/api/v1/outlines/${id}`,
      data
    );
    return response.data;
  },

  /**
   * 删除大纲
   */
  async deleteOutline(id: number): Promise<void> {
    await api.delete(`/api/v1/outlines/${id}`);
  },
};

export default outlineService;