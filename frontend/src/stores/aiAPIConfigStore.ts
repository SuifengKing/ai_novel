import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';
import { aiService } from '@/services/aiService';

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
 * AI API配置Store
 */
interface AIAPIConfigStore {
  apiConfigs: AIAPIConfig[];
  loading: boolean;
  error: string | null;

  // 获取API配置列表
  fetchAPIConfigs: () => Promise<void>;

  // 创建API配置
  createAPIConfig: (config: any) => Promise<AIAPIConfig>;

  // 更新API配置
  updateAPIConfig: (configId: number, config: any) => Promise<AIAPIConfig>;

  // 删除API配置
  deleteAPIConfig: (configId: number) => Promise<void>;

  // 设置错误
  setError: (error: string | null) => void;
}

export const useAIAPIConfigStore = create<AIAPIConfigStore>()(
  devtools(
    persist(
      (set, get) => ({
        apiConfigs: [],
        loading: false,
        error: null,

        fetchAPIConfigs: async () => {
          set({ loading: true, error: null });
          try {
            const response = await aiService.getAPIConfigs();
            set({ apiConfigs: response, loading: false });
          } catch (error: any) {
            const errorMessage = error.message || '获取AI配置失败';
            set({ error: errorMessage, loading: false });
          }
        },

        createAPIConfig: async (config) => {
          set({ loading: true, error: null });
          try {
            const newConfig = await aiService.createAPIConfig(config);
            set((state) => ({
              apiConfigs: [...state.apiConfigs, newConfig],
              loading: false,
            }));
            return newConfig;
          } catch (error: any) {
            const errorMessage = error.message || '创建AI配置失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        updateAPIConfig: async (configId, config) => {
          set({ loading: true, error: null });
          try {
            const updatedConfig = await aiService.updateAPIConfig(configId, config);
            set((state) => ({
              apiConfigs: state.apiConfigs.map((c) => (c.id === configId ? updatedConfig : c)),
              loading: false,
            }));
            return updatedConfig;
          } catch (error: any) {
            const errorMessage = error.message || '更新AI配置失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        deleteAPIConfig: async (configId) => {
          set({ loading: true, error: null });
          try {
            await aiService.deleteAPIConfig(configId);
            set((state) => ({
              apiConfigs: state.apiConfigs.filter((c) => c.id !== configId),
              loading: false,
            }));
          } catch (error: any) {
            const errorMessage = error.message || '删除AI配置失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        setError: (error) => {
          set({ error });
        },
      }),
      {
        name: 'ai-api-config-storage',
        partialize: (state) => ({
          apiConfigs: state.apiConfigs,
        }),
      }
    )
  )
);

export default useAIAPIConfigStore;