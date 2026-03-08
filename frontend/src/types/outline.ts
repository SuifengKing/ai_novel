/**
 * 大纲类型
 */
export interface Outline {
  id: number;
  project_id: number;
  title?: string;
  content: string;
  structure: Record<string, unknown> | null;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

/**
 * 创建大纲数据类型
 */
export interface CreateOutlineData {
  content: string;
  structure?: Record<string, unknown>;
  is_active?: boolean;
}

/**
 * 更新大纲数据类型
 */
export interface UpdateOutlineData {
  title?: string;
  content?: string;
  structure?: Record<string, unknown>;
  is_active?: boolean;
}

// eslint-disable-next-line @typescript-eslint/no-unused-vars
interface _Outline extends Outline {
  version?: number;
}

/**
 * 细纲类型
 */
export interface DetailedOutline {
  id: number;
  project_id: number;
  outline_id?: number;
  version: number;
  chapter_number: number;
  title?: string;
  content: string;
  created_at: string;
  updated_at: string;
}

/**
 * 创建细纲数据类型
 */
export interface CreateDetailedOutlineData {
  outline_id?: number;
  chapter_number: number;
  content: string;
}

/**
 * 更新细纲数据类型
 */
export interface UpdateDetailedOutlineData {
  chapter_number?: number;
  content?: string;
}