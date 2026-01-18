import { useState } from 'react';
import { useUIStore } from '@/stores/uiStore';

/**
 * AI生成参数类型
 */
export interface GenerateParams {
  reference_ids?: number[];
  length?: number;
  style?: string;
  temperature?: number;
}

/**
 * AI响应类型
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
 * AI Hook
 *
 * @returns { isGenerating, progress, error, generateContent }
 * @property isGenerating - 是否正在生成
 * @property progress - 生成进度
 * @property error - 错误信息
 * @property generateContent - 生成内容函数
 */
export function useAI() {
  const [isGenerating, setIsGenerating] = useState(false);
  const [progress, setProgress] = useState(0);
  const [error, setError] = useState<string | null>(null);
  const addToast = useUIStore((state) => state.addToast);

  /**
   * 生成内容
   *
   * @param _type - 生成类型
   * @param _params - 生成参数
   * @param _onProgress - 进度回调
   * @returns Promise<AIResponse>
   */
  const generateContent = async (
    // eslint-disable-next-line @typescript-eslint/no-unused-vars
    _type: string,
    // eslint-disable-next-line @typescript-eslint/no-unused-vars
    _params: GenerateParams,
    // eslint-disable-next-line @typescript-eslint/no-unused-vars
    _onProgress?: (chunk: string) => void
  ): Promise<AIResponse> => {
    setIsGenerating(true);
    setProgress(0);
    setError(null);

    try {
      // TODO: 实现实际的AI生成逻辑
      // 这里是模拟实现
      await new Promise((resolve) => setTimeout(resolve, 1000));

      const response: AIResponse = {
        content: '这是AI生成的内容',
        usage: {
          prompt_tokens: 100,
          completion_tokens: 50,
          total_tokens: 150,
        },
      };

      addToast({
        type: 'success',
        message: '生成成功',
      });

      return response;
    } catch (err: unknown) {
      const errorMessage = err instanceof Error ? err.message : '生成失败';
      setError(errorMessage);
      addToast({
        type: 'error',
        message: `生成失败: ${errorMessage}`,
      });
      throw err;
    } finally {
      setIsGenerating(false);
    }
  };

  return {
    isGenerating,
    progress,
    error,
    generateContent,
  };
}

export default useAI;