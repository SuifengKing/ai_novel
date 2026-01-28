/* eslint-disable @typescript-eslint/no-unused-vars */
import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';
import type { Worldview } from '@/types';

/**
 * 世界观状态管理
 */
interface WorldviewState {
  worldviews: Worldview[];
  currentWorldview: Worldview | null;
  loading: boolean;
  error: string | null;

  // 操作
  fetchWorldviews: (projectId: number) => Promise<void>;
  fetchWorldview: (id: number) => Promise<void>;
  createWorldview: (projectId: number, data: Partial<Worldview>) => Promise<Worldview>;
  updateWorldview: (id: number, data: Partial<Worldview>) => Promise<void>;
  deleteWorldview: (id: number) => Promise<void>;
  activateWorldview: (id: number) => Promise<void>;
  setCurrentWorldview: (worldview: Worldview | null) => void;
  clearError: () => void;
}

export const useWorldviewStore = create<WorldviewState>()(
  devtools(
    persist(
      (set, get) => ({
        // 初始状态
        worldviews: [],
        currentWorldview: null,
        loading: false,
        error: null,

        // 获取世界观列表
        fetchWorldviews: async (projectId: number) => {
          set({ loading: true, error: null });
          try {
            const { worldviewService } = await import('@/services/worldviewService');
            const worldviews = await worldviewService.getWorldviews(projectId);
            set({ worldviews, loading: false });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '获取世界观列表失败';
            set({ error: errorMessage, loading: false });
          }
        },

        // 获取世界观详情
        fetchWorldview: async (id: number) => {
          set({ loading: true, error: null });
          try {
            const { worldviewService } = await import('@/services/worldviewService');
            const worldview = await worldviewService.getWorldview(id);
            set({ currentWorldview: worldview, loading: false });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '获取世界观详情失败';
            set({ error: errorMessage, loading: false });
          }
        },

        // 创建世界观
        createWorldview: async (projectId: number, data: Partial<Worldview>) => {
          set({ loading: true, error: null });
          try {
            const { worldviewService } = await import('@/services/worldviewService');
            const newWorldview = await worldviewService.createWorldview(projectId, data);
            set({ worldviews: [...get().worldviews, newWorldview], loading: false });
            return newWorldview;
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '创建世界观失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 更新世界观
        updateWorldview: async (id: number, data: Partial<Worldview>) => {
          set({ loading: true, error: null });
          try {
            const { worldviewService } = await import('@/services/worldviewService');
            const updatedWorldview = await worldviewService.updateWorldview(id, data);
            set({
              worldviews: get().worldviews.map(w => w.id === id ? updatedWorldview : w),
              currentWorldview: get().currentWorldview?.id === id ? updatedWorldview : get().currentWorldview,
              loading: false
            });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '更新世界观失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 删除世界观
        deleteWorldview: async (id: number) => {
          set({ loading: true, error: null });
          try {
            const { worldviewService } = await import('@/services/worldviewService');
            await worldviewService.deleteWorldview(id);
            set({
              worldviews: get().worldviews.filter(w => w.id !== id),
              currentWorldview: get().currentWorldview?.id === id ? null : get().currentWorldview,
              loading: false
            });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '删除世界观失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 激活世界观
        activateWorldview: async (id: number) => {
          set({ loading: true, error: null });
          try {
            const { worldviewService } = await import('@/services/worldviewService');
            await worldviewService.activateWorldview(id);
            // 更新列表中的激活状态
            set({
              worldviews: get().worldviews.map(w => ({
                ...w,
                is_active: w.id === id
              })),
              loading: false
            });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '激活世界观失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 设置当前世界观
        setCurrentWorldview: (worldview: Worldview | null) => {
          set({ currentWorldview: worldview });
        },

        // 清除错误
        clearError: () => {
          set({ error: null });
        },
      }),
      {
        name: 'worldview-storage',
        partialize: (state) => ({
          currentWorldview: state.currentWorldview,
        }),
      }
    ),
    { name: 'WorldviewStore' }
  )
);

export default useWorldviewStore;