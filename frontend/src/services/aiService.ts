/* eslint-disable @typescript-eslint/no-explicit-any */
import api from './api';
import type {
  ChatMessage,
  ChatSession,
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
  async getSessions(projectId?: number): Promise<ChatSession[]> {
    // 注意:后端不支持project_id参数,这里暂时获取所有会话
    // 未来可能需要在前端过滤或后端添加project_id支持
    const response = await api.get<{ code: number; message: string; data: { items: ChatSession[] } }>('/ai/chat-sessions');
    return response.data.items;
  },

  /**
   * 获取AI对话会话详情
   */
  async getSession(sessionId: number): Promise<ChatSession> {
    const response = await api.get<{ code: number; message: string; data: ChatSession }>(`/ai/chat-sessions/${sessionId}`);
    return response.data;
  },

  /**
   * 创建AI对话会话
   */
  async createSession(projectId: number, templateId?: number, apiConfigId?: number): Promise<ChatSession> {
    // 如果没有传入apiConfigId，获取第一个可用的API配置
    let configId = apiConfigId;
    if (!configId) {
      const configs = await this.getAPIConfigs();
      if (configs.length === 0) {
        throw new Error('没有可用的AI配置,请先配置API');
      }
      configId = configs[0].id;
    }

    const response = await api.post<{ code: number; message: string; data: ChatSession }>('/ai/chat-sessions', {
      template_id: templateId,
      api_config_id: configId,
      session_name: '新对话',
    });
    return response.data;
  },

  /**
   * 删除AI对话会话
   */
  async deleteSession(sessionId: number): Promise<void> {
    await api.delete(`/ai/chat-sessions/${sessionId}`);
  },

  /**
   * 更新AI对话会话
   */
  async updateSession(sessionId: number, data: { session_name?: string; template_id?: number }): Promise<ChatSession> {
    const response = await api.put<{ code: number; message: string; data: ChatSession }>(`/ai/chat-sessions/${sessionId}`, data);
    return response.data;
  },

  /**
   * 获取对话消息列表
   */
  async getMessages(sessionId: number): Promise<ChatMessage[]> {
    const response = await api.get<{ code: number; message: string; data: { items: ChatMessage[] } }>(`/ai/chat-sessions/${sessionId}/messages`);
    return response.data.items;
  },

  /**
   * 发送消息（获取完整响应）
   */
  async sendMessage(
    sessionId: number,
    content: string,
    modelName: string = 'gpt-3.5-turbo',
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
        body: JSON.stringify({
          role: 'user', // 必填字段,表示用户消息
          content,
          model_name: modelName // 使用选择的模型
        }),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      // 读取完整的响应
      const responseText = await response.text();
      
      // 解析JSON响应
      const responseData = JSON.parse(responseText);
      
      // 提取AI回复内容
      if (responseData.code === 200 || responseData.code === 201) {
        const aiContent = responseData.data?.content || '';
        // 逐字符模拟流式输出效果
        let currentIndex = 0;
        const chunkSize = 5; // 每次追加的字符数
        
        const streamInterval = setInterval(() => {
          if (currentIndex < aiContent.length) {
            const chunk = aiContent.substring(currentIndex, currentIndex + chunkSize);
            onChunk(chunk);
            currentIndex += chunkSize;
          } else {
            clearInterval(streamInterval);
            onComplete?.();
          }
        }, 10); // 每10ms追加一次
      } else {
        throw new Error(responseData.message || '发送消息失败');
      }
    } catch (error) {
      onError?.(error as Error);
    }
  },

  /**
   * 生成灵感
   */
  async generateInspiration(params: InspirationParams): Promise<InspirationResponse> {
    // 统一参数名为custom_prompt
    const requestData = {
      api_config_id: params.api_config_id,
      custom_prompt: params.custom_prompt || params.input, // 兼容旧参数名
      count: params.count || 3,
      model_name: params.model_name,
    };
    const response = await api.post<InspirationResponse>('/ai/inspiration-generator', requestData);
    return response;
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
    return response;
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
    return response;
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
    return response;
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
    return response;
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
    return response;
  },

  /**
   * 生成章节（流式）
   */
  async generateChapter(
    projectId: number,
    params: GenerateParams & { custom_prompt?: string; chapter_number?: number },
    onChunk: (chunk: string) => void,
    onComplete?: () => void,
    onError?: (error: Error) => void
  ): Promise<void> {
    try {
      const response = await fetch(`${import.meta.env.VITE_API_BASE_URL}/ai/chapter-generator`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          project_id: projectId,
          api_config_id: params.api_config_id,
          model_name: params.model_name || 'gpt-3.5-turbo',
          custom_prompt: params.custom_prompt,
          chapter_number: params.chapter_number,
          context_chapter_count: 3,
          future_outline_count: 3,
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
   * 生成章节（非流式，用于生成页面）
   */
  async generateChapterStream(
    projectId: number,
    params: GenerateParams & { custom_prompt?: string; chapter_number?: number }
  ): Promise<AIResponse> {
    // 使用普通API调用章节生成
    const response = await api.post<AIResponse>(`/ai/chapter-generator`, {
      project_id: projectId,
      api_config_id: params.api_config_id,
      model_name: params.model_name || 'gpt-3.5-turbo',
      custom_prompt: params.custom_prompt,
      chapter_number: params.chapter_number,
      context_chapter_count: 3,
      future_outline_count: 3,
    });
    return response;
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

  /**
   * 获取模型列表
   */
  async getModels(configId: number): Promise<Array<{ id: string; name: string; description?: string }>> {
    const response = await api.get<{ code: number; message: string; data: { models: Array<{ id: string; name: string; description?: string }>; total: number } }>(`/ai/api-configs/${configId}/models`);
    return response.data.models;
  },
};

export default aiService;