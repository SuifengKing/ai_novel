import api from './api';
import type { DetailedOutline, CreateDetailedOutlineData, UpdateDetailedOutlineData } from '@/types';

/**
 * API响应类型
 */
interface ApiResponse<T> {
  code: number;
  message: string;
  data: T;
}

/**
 * 细纲列表响应类型
 */
interface DetailedOutlineListResponse {
  items: DetailedOutline[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

/**
 * 细纲服务
 */
export const detailedOutlineService = {
  /**
   * 获取细纲列表
   */
  async getDetailedOutlines(projectId: number): Promise<DetailedOutline[]> {
    const response = await api.get<ApiResponse<DetailedOutlineListResponse>>(
      `/api/v1/projects/${projectId}/detailed-outlines`
    );
    return response.data.items;
  },

  /**
   * 获取细纲详情
   */
  async getDetailedOutline(id: number): Promise<DetailedOutline> {
    const response = await api.get<ApiResponse<DetailedOutline>>(
      `/api/v1/detailed-outlines/${id}`
    );
    return response.data;
  },

  /**
   * 创建细纲
   */
  async createDetailedOutline(projectId: number, data: CreateDetailedOutlineData): Promise<DetailedOutline> {
    const response = await api.post<ApiResponse<DetailedOutline>>(
      `/api/v1/projects/${projectId}/detailed-outlines`,
      data
    );
    return response.data;
  },

  /**
   * 更新细纲
   */
  async updateDetailedOutline(id: number, data: UpdateDetailedOutlineData): Promise<DetailedOutline> {
    const response = await api.put<ApiResponse<DetailedOutline>>(
      `/api/v1/detailed-outlines/${id}`,
      data
    );
    return response.data;
  },

  /**
   * 删除细纲
   */
  async deleteDetailedOutline(id: number): Promise<void> {
    await api.delete(`/api/v1/detailed-outlines/${id}`);
  },
};

export default detailedOutlineService;