/**
 * 场景类型
 */
export interface Scene {
  id: number;
  project_id: number;
  version?: number;
  name: string;
  description?: string;
  scene_type?: string;
  others?: Record<string, unknown>;
  created_at: string;
  updated_at: string;
}

/**
 * 创建场景数据类型
 */
export interface CreateSceneData {
  name: string;
  description?: string;
  scene_type?: string;
}

/**
 * 更新场景数据类型
 */
export interface UpdateSceneData {
  name?: string;
  description?: string;
  scene_type?: string;
}