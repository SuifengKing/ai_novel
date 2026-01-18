import api from './api';
import type { Chapter } from '@/types';

/**
 * 章节服务
 */
export const chapterService = {
  /**
   * 获取章节列表
   */
  async getChapters(projectId: number): Promise<Chapter[]> {
    const response = await api.get<{ code: number; message: string; data: { items: Chapter[] } }>(
      `/api/v1/projects/${projectId}/chapters`
    );
    return response.data.items;
  },

  /**
   * 获取章节详情
   */
  async getChapter(id: number): Promise<Chapter> {
    const response = await api.get<{ code: number; message: string; data: Chapter }>(`/api/v1/chapters/${id}`);
    return response.data;
  },

  /**
   * 创建章节
   */
  async createChapter(projectId: number, data: Partial<Chapter>): Promise<Chapter> {
    const response = await api.post<{ code: number; message: string; data: Chapter }>(
      `/api/v1/projects/${projectId}/chapters`,
      data
    );
    return response.data;
  },

  /**
   * 更新章节
   */
  async updateChapter(id: number, data: Partial<Chapter>): Promise<Chapter> {
    const response = await api.put<{ code: number; message: string; data: Chapter }>(`/api/v1/chapters/${id}`, data);
    return response.data;
  },

  /**
   * 删除章节
   */
  async deleteChapter(id: number): Promise<void> {
    await api.delete(`/api/v1/chapters/${id}`);
  },

  /**
   * 切换章节版本
   */
  async switchVersion(id: number, version: number): Promise<Chapter> {
    const response = await api.post<{ code: number; message: string; data: Chapter }>(
      `/api/v1/chapters/${id}/switch-version`,
      { version }
    );
    return response.data;
  },

  /**
   * 获取章节版本列表
   */
  async getVersions(id: number): Promise<Chapter[]> {
    const response = await api.get<{ code: number; message: string; data: { items: Chapter[] } }>(
      `/api/v1/chapters/${id}/versions`
    );
    return response.data.items;
  },
};

export default chapterService;