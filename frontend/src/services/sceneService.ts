import api from './api';
import type { Scene, CreateSceneData, UpdateSceneData } from '@/types';

/**
 * API响应类型
 */
interface ApiResponse<T> {
  code: number;
  message: string;
  data: T;
}

/**
 * 场景列表响应类型
 */
interface SceneListResponse {
  items: Scene[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

/**
 * 场景服务
 */
export const sceneService = {
  /**
   * 获取场景列表
   */
  async getScenes(projectId: number): Promise<Scene[]> {
    const response = await api.get<ApiResponse<SceneListResponse>>(
      `/api/v1/projects/${projectId}/scenes`
    );
    return response.data.items;
  },

  /**
   * 获取场景详情
   */
  async getScene(id: number): Promise<Scene> {
    const response = await api.get<ApiResponse<Scene>>(`/api/v1/scenes/${id}`);
    return response.data;
  },

  /**
   * 创建场景
   */
  async createScene(projectId: number, data: CreateSceneData): Promise<Scene> {
    const response = await api.post<ApiResponse<Scene>>(
      `/api/v1/projects/${projectId}/scenes`,
      data
    );
    return response.data;
  },

  /**
   * 更新场景
   */
  async updateScene(id: number, data: UpdateSceneData): Promise<Scene> {
    const response = await api.put<ApiResponse<Scene>>(
      `/api/v1/scenes/${id}`,
      data
    );
    return response.data;
  },

  /**
   * 删除场景
   */
  async deleteScene(id: number): Promise<void> {
    await api.delete(`/api/v1/scenes/${id}`);
  },
};

export default sceneService;