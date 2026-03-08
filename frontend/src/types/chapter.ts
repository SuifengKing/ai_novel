/**
 * 章节类型
 */
export interface Chapter {
  id: number;
  project_id: number;
  outline_id?: number;
  detailed_outline_id?: number;
  version?: number;
  chapter_number: number;
  title: string;
  content: string;
  status?: string;
  created_at: string;
  updated_at: string;
}

/**
 * 创建章节数据类型
 */
export interface CreateChapterData {
  chapter_number: number;
  title: string;
  content?: string;
  outline_id?: number;
  detailed_outline_id?: number;
}

/**
 * 更新章节数据类型
 */
export interface UpdateChapterData {
  title?: string;
  content?: string;
  chapter_number?: number;
  outline_id?: number;
  detailed_outline_id?: number;
}