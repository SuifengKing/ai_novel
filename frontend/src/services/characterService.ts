import api from './api';
import type { Character, CreateCharacterData, UpdateCharacterData } from '@/types';

/**
 * 角色列表响应类型
 */
interface CharacterListResponse {
  items: Character[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}

/**
 * 角色服务
 */
export const characterService = {
  /**
   * 获取角色列表
   */
  async getCharacters(projectId: number): Promise<Character[]> {
    const response = await api.get<CharacterListResponse>(`/projects/${projectId}/characters`);
    return response.data.items;
  },

  /**
   * 获取角色详情
   */
  async getCharacter(id: number): Promise<Character> {
    const response = await api.get<Character>(`/characters/${id}`);
    return response.data;
  },

  /**
   * 创建角色
   */
  async createCharacter(projectId: number, data: CreateCharacterData): Promise<Character> {
    const response = await api.post<Character>(`/projects/${projectId}/characters`, data);
    return response.data;
  },

  /**
   * 更新角色
   */
  async updateCharacter(id: number, data: UpdateCharacterData): Promise<Character> {
    const response = await api.put<Character>(`/characters/${id}`, data);
    return response.data;
  },

  /**
   * 删除角色
   */
  async deleteCharacter(id: number): Promise<void> {
    await api.delete(`/characters/${id}`);
  },
};

export default characterService;
