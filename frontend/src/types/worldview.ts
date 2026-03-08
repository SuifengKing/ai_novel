/**
 * 世界观类型
 */
export interface Worldview {
  id: number;
  project_id: number;
  version: number;
  era_background: string;
  geography: string;
  social_structure: string;
  culture_customs: string;
  internal_rules: string;
  others?: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

/**
 * 创建世界观数据类型
 */
export interface CreateWorldviewData {
  version?: number;
  era_background?: string;
  geography?: string;
  social_structure?: string;
  culture_customs?: string;
  internal_rules?: string;
  others?: string;
  is_active?: boolean;
}

/**
 * 更新世界观数据类型
 */
export interface UpdateWorldviewData {
  era_background?: string;
  geography?: string;
  social_structure?: string;
  culture_customs?: string;
  internal_rules?: string;
  others?: string;
  is_active?: boolean;
}