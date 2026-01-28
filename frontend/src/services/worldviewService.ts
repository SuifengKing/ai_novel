import api from './api';
import type { Worldview, CreateWorldviewData, UpdateWorldviewData } from '@/types';

/**
 * API响应类型
 */
interface ApiResponse<T> {
  code: number;
  message: string;
  data: T;
}

/**
 * 世界观列表响应类型
 */
interface WorldviewListResponse {
  items: Worldview[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

/**
 * 世界观服务
 */
export const worldviewService = {
  /**
   * 获取世界观列表
   */
  async getWorldviews(projectId: number): Promise<Worldview[]> {
    const response = await api.get<ApiResponse<WorldviewListResponse>>(
      `/projects/${projectId}/worldviews`
    );
    return response.data.items;
  },

  /**
   * 获取世界观详情
   */
  async getWorldview(id: number): Promise<Worldview> {
    const response = await api.get<ApiResponse<Worldview>>(`/worldviews/${id}`);
    return response.data;
  },

  /**
   * 创建世界观
   */
  async createWorldview(projectId: number, data: CreateWorldviewData): Promise<Worldview> {
    const response = await api.post<ApiResponse<Worldview>>(
      `/projects/${projectId}/worldviews`,
      data
    );
    return response.data;
  },

  /**
   * 更新世界观
   */
  async updateWorldview(id: number, data: UpdateWorldviewData): Promise<Worldview> {
    const response = await api.put<ApiResponse<Worldview>>(
      `/worldviews/${id}`,
      data
    );
    return response.data;
  },

  /**
   * 删除世界观
   */
  async deleteWorldview(id: number): Promise<void> {
    await api.delete(`/worldviews/${id}`);
  },

  /**
   * 激活世界观
   */
  async activateWorldview(id: number): Promise<void> {
    await api.put(`/worldviews/${id}`, { is_active: true });
  },
};

export default worldviewService;