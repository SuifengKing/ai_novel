/* eslint-disable @typescript-eslint/no-unused-vars */
import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';
import type { Outline, CreateOutlineData, UpdateOutlineData } from '@/types';

/**
 * 大纲状态管理
 */
interface OutlineState {
  outlines: Outline[];
  currentOutline: Outline | null;
  loading: boolean;
  error: string | null;

  // 操作
  fetchOutlines: (projectId: number) => Promise<void>;
  fetchOutline: (id: number) => Promise<void>;
  createOutline: (projectId: number, data: Partial<Outline>) => Promise<Outline>;
  updateOutline: (id: number, data: Partial<Outline>) => Promise<void>;
  deleteOutline: (id: number) => Promise<void>;
  activateOutline: (id: number) => Promise<void>;
  setCurrentOutline: (outline: Outline | null) => void;
  clearError: () => void;
}

export const useOutlineStore = create<OutlineState>()(
  devtools(
    persist(
      (set, get) => ({
        // 初始状态
        outlines: [],
        currentOutline: null,
        loading: false,
        error: null,

        // 获取大纲列表
        fetchOutlines: async (projectId: number) => {
          set({ loading: true, error: null });
          try {
            const { outlineService } = await import('@/services/outlineService');
            const outlines = await outlineService.getOutlines(projectId);
            set({ outlines, loading: false });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '获取大纲列表失败';
            set({ error: errorMessage, loading: false });
          }
        },

        // 获取大纲详情
        fetchOutline: async (id: number) => {
          set({ loading: true, error: null });
          try {
            const { outlineService } = await import('@/services/outlineService');
            const outline = await outlineService.getOutline(id);
            set({ currentOutline: outline, loading: false });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '获取大纲详情失败';
            set({ error: errorMessage, loading: false });
          }
        },

        // 创建大纲
        createOutline: async (projectId: number, data: Partial<Outline>) => {
          set({ loading: true, error: null });
          try {
            const { outlineService } = await import('@/services/outlineService');
            const newOutline = await outlineService.createOutline(projectId, data as CreateOutlineData);
            set({ outlines: [...get().outlines, newOutline], loading: false });
            return newOutline;
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '创建大纲失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 更新大纲
        updateOutline: async (id: number, data: Partial<Outline>) => {
          set({ loading: true, error: null });
          try {
            const { outlineService } = await import('@/services/outlineService');
            const updatedOutline = await outlineService.updateOutline(id, data as UpdateOutlineData);
            set({
              outlines: get().outlines.map(o => o.id === id ? updatedOutline : o),
              currentOutline: get().currentOutline?.id === id ? updatedOutline : get().currentOutline,
              loading: false
            });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '更新大纲失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 删除大纲
        deleteOutline: async (id: number) => {
          set({ loading: true, error: null });
          try {
            const { outlineService } = await import('@/services/outlineService');
            await outlineService.deleteOutline(id);
            set({
              outlines: get().outlines.filter(o => o.id !== id),
              currentOutline: get().currentOutline?.id === id ? null : get().currentOutline,
              loading: false
            });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '删除大纲失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 激活大纲
        activateOutline: async (id: number) => {
          set({ loading: true, error: null });
          try {
            const { outlineService } = await import('@/services/outlineService');
            await outlineService.activateOutline(id);
            // 更新列表中的激活状态
            set({
              outlines: get().outlines.map(o => ({
                ...o,
                is_active: o.id === id
              })),
              loading: false
            });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '激活大纲失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 设置当前大纲
        setCurrentOutline: (outline: Outline | null) => {
          set({ currentOutline: outline });
        },

        // 清除错误
        clearError: () => {
          set({ error: null });
        },
      }),
      {
        name: 'outline-storage',
        partialize: (state) => ({
          currentOutline: state.currentOutline,
        }),
      }
    ),
    { name: 'OutlineStore' }
  )
);

export default useOutlineStore;