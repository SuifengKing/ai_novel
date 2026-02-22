import api from './api';
import type {
  Inspiration,
  CreateInspirationParams,
  UpdateInspirationParams,
  InspirationQueryParams,
  InspirationListResponse,
} from '@/types/inspiration';

/**
 * 灵感服务
 */
export const inspirationService = {
  /**
   * 创建灵感（生成并保存）
   */
  async create(params: CreateInspirationParams): Promise<Inspiration> {
    const response = await api.post<{ code: number; message: string; data: Inspiration }>(
      '/inspirations',
      params
    );
    return response.data;
  },

  /**
   * 获取灵感列表
   */
  async getList(params?: InspirationQueryParams): Promise<InspirationListResponse> {
    const response = await api.get<{ code: number; message: string; data: InspirationListResponse }>(
      '/inspirations',
      { params }
    );
    return response.data;
  },

  /**
   * 获取灵感详情
   */
  async getById(id: number): Promise<Inspiration> {
    const response = await api.get<{ code: number; message: string; data: Inspiration }>(
      `/inspirations/${id}`
    );
    return response.data;
  },

  /**
   * 更新灵感
   */
  async update(id: number, params: UpdateInspirationParams): Promise<Inspiration> {
    const response = await api.put<{ code: number; message: string; data: Inspiration }>(
      `/inspirations/${id}`,
      params
    );
    return response.data;
  },

  /**
   * 切换收藏状态
   */
  async toggleFavorite(id: number, isFavorite: boolean): Promise<{ id: number; is_favorite: boolean }> {
    const response = await api.put<{ code: number; message: string; data: { id: number; is_favorite: boolean } }>(
      `/inspirations/${id}/favorite`,
      { is_favorite: isFavorite }
    );
    return response.data;
  },

  /**
   * 删除灵感
   */
  async delete(id: number): Promise<void> {
    await api.delete(`/inspirations/${id}`);
  },
};

export default inspirationService;
