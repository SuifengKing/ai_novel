import api from './api';
import type { ChatSession, ChatMessage, AIResponse, InspirationResponse, GenerateParams, InspirationParams } from '@/types';

/**
 * AI API配置接口
 */
interface AIAPIConfig {
  id: number;
  provider_name: string;
  api_url: string;
  api_key?: string;
  model_name: string;
  is_enabled: boolean;
  created_at: string;
  updated_at: string;
}

/**
 * AI服务
 */
export const aiService = {
  /**
   * 获取对话列表
   */
  async getSessions(): Promise<ChatSession[]> {
    const response = await api.get<{ items: ChatSession[] }>('/ai/chat-sessions');
    return response.data.items;
  },

  /**
   * 获取对话详情
   */
  async getSession(sessionId: number): Promise<ChatSession> {
    const response = await api.get<ChatSession>(`/ai/chat-sessions/${sessionId}`);
    return response.data;
  },

  /**
   * 创建对话
   */
  async createSession(templateId?: number, configId?: number): Promise<ChatSession> {
    const response = await api.post<ChatSession>('/ai/chat-sessions', {
      template_id: templateId,
      api_config_id: configId,
      session_name: '新对话',
    });
    return response.data;
  },

  /**
   * 更新对话
   */
  async updateSession(sessionId: number, data: { session_name?: string }): Promise<ChatSession> {
    const response = await api.put<ChatSession>(`/ai/chat-sessions/${sessionId}`, data);
    return response.data;
  },

  /**
   * 删除对话
   */
  async deleteSession(sessionId: number): Promise<void> {
    await api.delete(`/ai/chat-sessions/${sessionId}`);
  },

  /**
   * 获取对话消息列表
   */
  async getMessages(sessionId: number): Promise<ChatMessage[]> {
    const response = await api.get<{ items: ChatMessage[] }>(`/ai/chat-sessions/${sessionId}/messages`);
    return response.data.items;
  },

  /**
   * 发送消息
   */
  async sendMessage(
    sessionId: number,
    content: string,
    modelName: string,
    onChunk?: (chunk: string) => void,
    apiConfigId?: number
  ): Promise<ChatMessage> {
    const response = await api.post<{ message: ChatMessage; stream_url: string }>(
      `/ai/chat-sessions/${sessionId}/messages/stream`,
      {
        content,
        model_name: modelName,
        api_config_id: apiConfigId,
      }
    );

    // 如果有流式URL和回调，处理流式响应
    if (response.data.stream_url && onChunk) {
      // TODO: 实现SSE流式读取
    }

    return response.data.message;
  },

  /**
   * 生成灵感
   */
  async generateInspiration(params: InspirationParams): Promise<InspirationResponse> {
    const requestData = {
      api_config_id: params.api_config_id,
      custom_prompt: params.custom_prompt || params.input,
      count: params.count || 3,
      model_name: params.model_name || 'gpt-3.5-turbo',
    };
    const response = await api.post<InspirationResponse>('/ai/inspiration-generator', requestData);
    return response.data;
  },

  /**
   * 生成世界观
   */
  async generateWorldview(
    projectId: number,
    params: GenerateParams & { custom_prompt?: string }
  ): Promise<AIResponse> {
    const response = await api.post<AIResponse>(`/ai/worldview-generator`, {
      project_id: projectId,
      api_config_id: params.api_config_id,
      model_name: params.model_name || 'gpt-3.5-turbo',
      custom_prompt: params.custom_prompt,
    });
    return response.data;
  },

  /**
   * 生成角色
   */
  async generateCharacter(
    projectId: number,
    params: GenerateParams & { custom_prompt?: string }
  ): Promise<AIResponse> {
    const response = await api.post<AIResponse>(`/ai/character-generator`, {
      project_id: projectId,
      api_config_id: params.api_config_id,
      model_name: params.model_name || 'gpt-3.5-turbo',
      custom_prompt: params.custom_prompt,
    });
    return response.data;
  },

  /**
   * 生成场景
   */
  async generateScene(
    projectId: number,
    params: GenerateParams & { custom_prompt?: string }
  ): Promise<AIResponse> {
    const response = await api.post<AIResponse>(`/ai/scene-generator`, {
      project_id: projectId,
      api_config_id: params.api_config_id,
      model_name: params.model_name || 'gpt-3.5-turbo',
      custom_prompt: params.custom_prompt,
    });
    return response.data;
  },

  /**
   * 生成大纲
   */
  async generateOutline(
    projectId: number,
    params: GenerateParams & { custom_prompt?: string }
  ): Promise<AIResponse> {
    const response = await api.post<AIResponse>(`/ai/outline-generator`, {
      project_id: projectId,
      api_config_id: params.api_config_id,
      model_name: params.model_name || 'gpt-3.5-turbo',
      custom_prompt: params.custom_prompt,
    });
    return response.data;
  },

  /**
   * 生成细纲
   */
  async generateDetailedOutline(
    projectId: number,
    params: GenerateParams & { custom_prompt?: string; chapter_count?: number }
  ): Promise<AIResponse> {
    const response = await api.post<AIResponse>(`/ai/detailed-outline-generator`, {
      project_id: projectId,
      api_config_id: params.api_config_id,
      model_name: params.model_name || 'gpt-3.5-turbo',
      custom_prompt: params.custom_prompt,
      chapter_count: params.chapter_count,
    });
    return response.data;
  },

  /**
   * 生成章节（流式）
   */
  async generateChapterStream(
    projectId: number,
    params: GenerateParams & { custom_prompt?: string; chapter_number?: number }
  ): Promise<AIResponse> {
    const response = await api.post<AIResponse>(`/ai/chapter-generator`, {
      project_id: projectId,
      api_config_id: params.api_config_id,
      model_name: params.model_name || 'gpt-3.5-turbo',
      custom_prompt: params.custom_prompt,
      chapter_number: params.chapter_number,
      context_chapter_count: 3,
      future_outline_count: 3,
    });
    return response.data;
  },

  /**
   * 润色内容
   */
  async polish(content: string, style: string): Promise<AIResponse> {
    const response = await api.post<AIResponse>('/ai/polish', {
      content,
      style,
    });
    return response.data;
  },

  /**
   * 获取对话模板列表
   */
  async getTemplates(): Promise<unknown[]> {
    const response = await api.get<unknown[]>('/ai/templates');
    return response.data;
  },

  /**
   * 获取AI API配置列表
   */
  async getAPIConfigs(): Promise<AIAPIConfig[]> {
    const response = await api.get<{ items: AIAPIConfig[] }>('/ai/api-configs');
    return response.data.items;
  },

  /**
   * 创建AI API配置
   */
  async createAPIConfig(config: Record<string, unknown>): Promise<AIAPIConfig> {
    const response = await api.post<AIAPIConfig>('/ai/api-configs', config);
    return response.data;
  },

  /**
   * 更新AI API配置
   */
  async updateAPIConfig(configId: number, config: Record<string, unknown>): Promise<AIAPIConfig> {
    const response = await api.put<AIAPIConfig>(`/ai/api-configs/${configId}`, config);
    return response.data;
  },

  /**
   * 删除AI API配置
   */
  async deleteAPIConfig(configId: number): Promise<void> {
    await api.delete(`/ai/api-configs/${configId}`);
  },

  /**
   * 获取模型列表
   */
  async getModels(configId: number): Promise<Array<{ id: string; name: string; description?: string }>> {
    const response = await api.get<{ models: Array<{ id: string; name: string; description?: string }>; total: number }>(`/ai/api-configs/${configId}/models`);
    return response.data.models;
  },
};

export default aiService;
