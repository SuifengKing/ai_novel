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
      `/api/v1/projects/${projectId}/worldviews`
    );
    return response.data.items;
  },

  /**
   * 获取世界观详情
   */
  async getWorldview(id: number): Promise<Worldview> {
    const response = await api.get<ApiResponse<Worldview>>(`/api/v1/worldviews/${id}`);
    return response.data;
  },

  /**
   * 创建世界观
   */
  async createWorldview(projectId: number, data: CreateWorldviewData): Promise<Worldview> {
    const response = await api.post<ApiResponse<Worldview>>(
      `/api/v1/projects/${projectId}/worldviews`,
      data
    );
    return response.data;
  },

  /**
   * 更新世界观
   */
  async updateWorldview(id: number, data: UpdateWorldviewData): Promise<Worldview> {
    const response = await api.put<ApiResponse<Worldview>>(
      `/api/v1/worldviews/${id}`,
      data
    );
    return response.data;
  },

  /**
   * 删除世界观
   */
  async deleteWorldview(id: number): Promise<void> {
    await api.delete(`/api/v1/worldviews/${id}`);
  },
};

export default worldviewService;