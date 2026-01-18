/**
 * 角色类型
 */
export interface Character {
  id: number;
  project_id: number;
  version: number;
  name: string;
  age?: number;
  appearance?: string;
  personality?: string;
  background_story?: string;
  abilities?: string;
  growth_arc?: string;
  relationships?: Record<string, string[]>;
  created_at: string;
  updated_at: string;
}

/**
 * 创建角色数据类型
 */
export interface CreateCharacterData {
  name: string;
  age?: number;
  appearance?: string;
  personality?: string;
  background_story?: string;
  abilities?: string;
  growth_arc?: string;
  relationships?: Record<string, string[]>;
}

/**
 * 更新角色数据类型
 */
export interface UpdateCharacterData {
  name?: string;
  age?: number;
  appearance?: string;
  personality?: string;
  background_story?: string;
  abilities?: string;
  growth_arc?: string;
  relationships?: Record<string, string[]>;
}