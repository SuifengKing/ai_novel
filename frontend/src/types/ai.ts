/**
 * AI相关类型定义
 */

/**
 * AI对话消息角色类型
 */
export type ChatRole = 'user' | 'assistant' | 'system';

/**
 * AI对话消息接口
 */
export interface ChatMessage {
  id: number;
  session_id: number;
  role: ChatRole;
  content: string;
  created_at: string;
}

/**
 * AI对话会话接口
 */
export interface ChatSession {
  id: number;
  template_id: number | null;
  api_config_id: number;
  session_name: string | null;
  created_at: string;
  updated_at: string;
  message_count?: number;
}

/**
 * AI生成参数接口
 */
export interface GenerateParams {
  reference_ids?: number[];
  length?: number;
  style?: string;
  temperature?: number;
  api_config_id?: number;
  model_name?: string;
  custom_prompt?: string;
  chapter_count?: number;
}

/**
 * AI响应接口
 */
export interface AIResponse {
  content: string;
  usage?: {
    prompt_tokens: number;
    completion_tokens: number;
    total_tokens: number;
  };
}

/**
 * 灵感生成参数接口
 */
export interface InspirationParams {
  keywords?: string[];
  count?: number;
  style?: string;
  api_config_id?: number;
  custom_prompt?: string;
  input?: string;
  model_name?: string;
}

/**
 * 灵感生成响应接口
 */
export interface InspirationResponse {
  items: Array<{
    title: string;
    content: string;
    tags: string[];
  }>;
}