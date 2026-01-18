/* eslint-disable @typescript-eslint/no-explicit-any */
import api from './api';
import type {
  ChatMessage,
  GenerateParams,
  AIResponse,
  InspirationParams,
  InspirationResponse,
} from '@/types';

/**
 * AI服务
 */
export const aiService = {
  /**
   * 获取AI对话会话列表
   */
  async getSessions(projectId: number): Promise<any[]> {
    const response = await api.get<any[]>(`/ai/sessions?project_id=${projectId}`);
    return response;
  },

  /**
   * 获取AI对话会话详情
   */
  async getSession(sessionId: number): Promise<any> {
    const response = await api.get<any>(`/ai/sessions/${sessionId}`);
    return response;
  },

  /**
   * 创建AI对话会话
   */
  async createSession(projectId: number, templateId?: number): Promise<any> {
    const response = await api.post<any>('/ai/sessions', {
      project_id: projectId,
      template_id: templateId,
    });
    return response;
  },

  /**
   * 删除AI对话会话
   */
  async deleteSession(sessionId: number): Promise<void> {
    await api.delete(`/ai/sessions/${sessionId}`);
  },

  /**
   * 获取对话消息列表
   */
  async getMessages(sessionId: number): Promise<ChatMessage[]> {
    const response = await api.get<ChatMessage[]>(`/ai/sessions/${sessionId}/messages`);
    return response;
  },

  /**
   * 发送消息（流式输出）
   */
  async sendMessage(
    sessionId: number,
    content: string,
    onChunk: (chunk: string) => void,
    onComplete?: () => void,
    onError?: (error: Error) => void
  ): Promise<void> {
    try {
      const response = await fetch(`${import.meta.env.VITE_API_BASE_URL}/ai/chat-sessions/${sessionId}/messages`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ content }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const reader = response.body?.getReader();
      const decoder = new TextDecoder();

      if (!reader) {
        throw new Error('Response body is not readable');
      }

      while (true) {
        const { done, value } = await reader.read();
        if (done) break;

        const chunk = decoder.decode(value, { stream: true });
        onChunk(chunk);
      }

      onComplete?.();
    } catch (error) {
      onError?.(error as Error);
    }
  },

  /**
   * 生成灵感
   */
  async generateInspiration(params: InspirationParams): Promise<InspirationResponse> {
    const response = await api.post<InspirationResponse>('/ai/inspiration', params);
    return response;
  },

  /**
   * 生成世界观
   */
  async generateWorldview(
    projectId: number,
    params: GenerateParams
  ): Promise<AIResponse> {
    const response = await api.post<AIResponse>(`/ai/generate/worldview`, {
      project_id: projectId,
      ...params,
    });
    return response;
  },

  /**
   * 生成角色
   */
  async generateCharacter(
    projectId: number,
    params: GenerateParams
  ): Promise<AIResponse> {
    const response = await api.post<AIResponse>(`/ai/generate/character`, {
      project_id: projectId,
      ...params,
    });
    return response;
  },

  /**
   * 生成场景
   */
  async generateScene(
    projectId: number,
    params: GenerateParams
  ): Promise<AIResponse> {
    const response = await api.post<AIResponse>(`/ai/generate/scene`, {
      project_id: projectId,
      ...params,
    });
    return response;
  },

  /**
   * 生成大纲
   */
  async generateOutline(
    projectId: number,
    params: GenerateParams
  ): Promise<AIResponse> {
    const response = await api.post<AIResponse>(`/ai/generate/outline`, {
      project_id: projectId,
      ...params,
    });
    return response;
  },

  /**
   * 生成细纲
   */
  async generateDetailedOutline(
    projectId: number,
    params: GenerateParams
  ): Promise<AIResponse> {
    const response = await api.post<AIResponse>(`/ai/generate/detailed-outline`, {
      project_id: projectId,
      ...params,
    });
    return response;
  },

  /**
   * 生成章节
   */
  async generateChapter(
    projectId: number,
    params: GenerateParams,
    onChunk: (chunk: string) => void,
    onComplete?: () => void,
    onError?: (error: Error) => void
  ): Promise<void> {
    try {
      const response = await fetch(`${import.meta.env.VITE_API_BASE_URL}/ai/generate/chapter`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          project_id: projectId,
          ...params,
        }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const reader = response.body?.getReader();
      const decoder = new TextDecoder();

      if (!reader) {
        throw new Error('Response body is not readable');
      }

      while (true) {
        const { done, value } = await reader.read();
        if (done) break;

        const chunk = decoder.decode(value, { stream: true });
        onChunk(chunk);
      }

      onComplete?.();
    } catch (error) {
      onError?.(error as Error);
    }
  },

  /**
   * 润色内容
   */
  async polish(content: string, style: string): Promise<AIResponse> {
    const response = await api.post<AIResponse>('/ai/polish', {
      content,
      style,
    });
    return response;
  },

  /**
   * 获取对话模板列表
   */
  async getTemplates(): Promise<any[]> {
    const response = await api.get<any[]>('/ai/templates');
    return response;
  },

  /**
   * 获取AI API配置列表
   */
  async getAPIConfigs(): Promise<any[]> {
    const response = await api.get<{ code: number; message: string; data: { items: any[] } }>('/ai/api-configs');
    return response.data.items;
  },

  /**
   * 创建AI API配置
   */
  async createAPIConfig(config: any): Promise<any> {
    const response = await api.post<any>('/ai/api-configs', config);
    return response.data;
  },

  /**
   * 更新AI API配置
   */
  async updateAPIConfig(configId: number, config: any): Promise<any> {
    const response = await api.put<any>(`/ai/api-configs/${configId}`, config);
    return response.data;
  },

  /**
   * 删除AI API配置
   */
  async deleteAPIConfig(configId: number): Promise<void> {
    await api.delete(`/ai/api-configs/${configId}`);
  },
};

export default aiService;