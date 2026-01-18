import api from './api';

/**
 * AI生成器服务
 */
export const aiGeneratorService = {
  /**
   * 生成世界观
   */
  async generateWorldview(projectId: number, apiConfigId: number, modelName: string = 'gpt-3.5-turbo') {
    const response = await api.post('/ai/worldview-generator', {
      project_id: projectId,
      api_config_id: apiConfigId,
      model_name: modelName,
    });
    return response.data;
  },

  /**
   * 生成角色
   */
  async generateCharacter(projectId: number, apiConfigId: number, characterType: string = 'protagonist', modelName: string = 'gpt-3.5-turbo') {
    const response = await api.post('/ai/character-generator', {
      project_id: projectId,
      api_config_id: apiConfigId,
      character_type: characterType,
      model_name: modelName,
    });
    return response.data;
  },

  /**
   * 生成大纲
   */
  async generateOutline(projectId: number, apiConfigId: number, characterIds: number[] = [], modelName: string = 'gpt-3.5-turbo') {
    const response = await api.post('/ai/outline-generator', {
      project_id: projectId,
      api_config_id: apiConfigId,
      character_ids: characterIds,
      model_name: modelName,
    });
    return response.data;
  },

  /**
   * 生成细纲
   */
  async generateDetailedOutline(projectId: number, apiConfigId: number, outlineId: number, chapterCount: number = 10, modelName: string = 'gpt-3.5-turbo') {
    const response = await api.post('/ai/detailed-outline-generator', {
      project_id: projectId,
      api_config_id: apiConfigId,
      outline_id: outlineId,
      chapter_count: chapterCount,
      model_name: modelName,
    });
    return response.data;
  },

  /**
   * 生成章节（流式）
   */
  async generateChapterStream(
    projectId: number,
    apiConfigId: number,
    detailedOutlineId: number,
    contextChapterCount: number = 0,
    modelName: string = 'gpt-3.5-turbo',
    onChunk: (chunk: string) => void,
    onComplete?: () => void,
    onError?: (error: Error) => void
  ) {
    try {
      const response = await fetch(`${import.meta.env.VITE_API_BASE_URL}/ai/chapter-generator-stream`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          api_config_id: apiConfigId,
          project_id: projectId,
          detailed_outline_id: detailedOutlineId,
          context_chapter_count: contextChapterCount,
          model_name: modelName,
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
   * 生成灵感
   */
  async generateInspiration(apiConfigId: number, input: string, count: number = 3, modelName: string = 'gpt-3.5-turbo') {
    const response = await api.post('/ai/inspiration-generator', {
      api_config_id: apiConfigId,
      input,
      count,
      model_name: modelName,
    });
    return response.data;
  },
};

export default aiGeneratorService;