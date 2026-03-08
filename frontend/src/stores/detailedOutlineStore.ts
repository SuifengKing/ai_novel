/* eslint-disable @typescript-eslint/no-unused-vars */
import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';
import type { DetailedOutline, CreateDetailedOutlineData } from '@/types';

/**
 * 细纲状态管理
 */
interface DetailedOutlineState {
  detailedOutlines: DetailedOutline[];
  currentDetailedOutline: DetailedOutline | null;
  loading: boolean;
  error: string | null;

  // 操作
  fetchDetailedOutlines: (projectId: number) => Promise<void>;
  fetchDetailedOutline: (id: number) => Promise<void>;
  createDetailedOutline: (projectId: number, data: Partial<DetailedOutline>) => Promise<DetailedOutline>;
  updateDetailedOutline: (id: number, data: Partial<DetailedOutline>) => Promise<void>;
  deleteDetailedOutline: (id: number) => Promise<void>;
  setCurrentDetailedOutline: (detailedOutline: DetailedOutline | null) => void;
  clearError: () => void;
}

export const useDetailedOutlineStore = create<DetailedOutlineState>()(
  devtools(
    persist(
      (set, get) => ({
        // 初始状态
        detailedOutlines: [],
        currentDetailedOutline: null,
        loading: false,
        error: null,

        // 获取细纲列表
        fetchDetailedOutlines: async (projectId: number) => {
          set({ loading: true, error: null });
          try {
            const { detailedOutlineService } = await import('@/services/detailedOutlineService');
            const detailedOutlines = await detailedOutlineService.getDetailedOutlines(projectId);
            set({ detailedOutlines, loading: false });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '获取细纲列表失败';
            set({ error: errorMessage, loading: false });
          }
        },

        // 获取细纲详情
        fetchDetailedOutline: async (id: number) => {
          set({ loading: true, error: null });
          try {
            const { detailedOutlineService } = await import('@/services/detailedOutlineService');
            const detailedOutline = await detailedOutlineService.getDetailedOutline(id);
            set({ currentDetailedOutline: detailedOutline, loading: false });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '获取细纲详情失败';
            set({ error: errorMessage, loading: false });
          }
        },

        // 创建细纲
        createDetailedOutline: async (projectId: number, data: Partial<DetailedOutline>) => {
          set({ loading: true, error: null });
          try {
            const { detailedOutlineService } = await import('@/services/detailedOutlineService');
            const newDetailedOutline = await detailedOutlineService.createDetailedOutline(projectId, data as CreateDetailedOutlineData);
            set({ detailedOutlines: [...get().detailedOutlines, newDetailedOutline], loading: false });
            return newDetailedOutline;
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '创建细纲失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 更新细纲
        updateDetailedOutline: async (id: number, data: Partial<DetailedOutline>) => {
          set({ loading: true, error: null });
          try {
            const { detailedOutlineService } = await import('@/services/detailedOutlineService');
            const updatedDetailedOutline = await detailedOutlineService.updateDetailedOutline(id, data);
            set({
              detailedOutlines: get().detailedOutlines.map(d => d.id === id ? updatedDetailedOutline : d),
              currentDetailedOutline: get().currentDetailedOutline?.id === id ? updatedDetailedOutline : get().currentDetailedOutline,
              loading: false
            });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '更新细纲失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 删除细纲
        deleteDetailedOutline: async (id: number) => {
          set({ loading: true, error: null });
          try {
            const { detailedOutlineService } = await import('@/services/detailedOutlineService');
            await detailedOutlineService.deleteDetailedOutline(id);
            set({
              detailedOutlines: get().detailedOutlines.filter(d => d.id !== id),
              currentDetailedOutline: get().currentDetailedOutline?.id === id ? null : get().currentDetailedOutline,
              loading: false
            });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '删除细纲失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 设置当前细纲
        setCurrentDetailedOutline: (detailedOutline: DetailedOutline | null) => {
          set({ currentDetailedOutline: detailedOutline });
        },

        // 清除错误
        clearError: () => {
          set({ error: null });
        },
      }),
      {
        name: 'detailed-outline-storage',
        partialize: (state) => ({
          currentDetailedOutline: state.currentDetailedOutline,
        }),
      }
    ),
    { name: 'DetailedOutlineStore' }
  )
);

export default useDetailedOutlineStore;