/* eslint-disable @typescript-eslint/no-unused-vars */
import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';
import type { Scene, CreateSceneData } from '@/types';

/**
 * 场景状态管理
 */
interface SceneState {
  scenes: Scene[];
  currentScene: Scene | null;
  loading: boolean;
  error: string | null;

  // 操作
  fetchScenes: (projectId: number) => Promise<void>;
  fetchScene: (id: number) => Promise<void>;
  createScene: (projectId: number, data: Partial<Scene>) => Promise<Scene>;
  updateScene: (id: number, data: Partial<Scene>) => Promise<void>;
  deleteScene: (id: number) => Promise<void>;
  setCurrentScene: (scene: Scene | null) => void;
  clearError: () => void;
}

export const useSceneStore = create<SceneState>()(
  devtools(
    persist(
      (set, get) => ({
        // 初始状态
        scenes: [],
        currentScene: null,
        loading: false,
        error: null,

        // 获取场景列表
        fetchScenes: async (projectId: number) => {
          set({ loading: true, error: null });
          try {
            const { sceneService } = await import('@/services/sceneService');
            const scenes = await sceneService.getScenes(projectId);
            set({ scenes, loading: false });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '获取场景列表失败';
            set({ error: errorMessage, loading: false });
          }
        },

        // 获取场景详情
        fetchScene: async (id: number) => {
          set({ loading: true, error: null });
          try {
            const { sceneService } = await import('@/services/sceneService');
            const scene = await sceneService.getScene(id);
            set({ currentScene: scene, loading: false });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '获取场景详情失败';
            set({ error: errorMessage, loading: false });
          }
        },

        // 创建场景
        createScene: async (projectId: number, data: Partial<Scene>) => {
          set({ loading: true, error: null });
          try {
            const { sceneService } = await import('@/services/sceneService');
            const newScene = await sceneService.createScene(projectId, data as CreateSceneData);
            set({ scenes: [...get().scenes, newScene], loading: false });
            return newScene;
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '创建场景失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 更新场景
        updateScene: async (id: number, data: Partial<Scene>) => {
          set({ loading: true, error: null });
          try {
            const { sceneService } = await import('@/services/sceneService');
            const updatedScene = await sceneService.updateScene(id, data);
            set({
              scenes: get().scenes.map(s => s.id === id ? updatedScene : s),
              currentScene: get().currentScene?.id === id ? updatedScene : get().currentScene,
              loading: false
            });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '更新场景失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 删除场景
        deleteScene: async (id: number) => {
          set({ loading: true, error: null });
          try {
            const { sceneService } = await import('@/services/sceneService');
            await sceneService.deleteScene(id);
            set({
              scenes: get().scenes.filter(s => s.id !== id),
              currentScene: get().currentScene?.id === id ? null : get().currentScene,
              loading: false
            });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '删除场景失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 设置当前场景
        setCurrentScene: (scene: Scene | null) => {
          set({ currentScene: scene });
        },

        // 清除错误
        clearError: () => {
          set({ error: null });
        },
      }),
      {
        name: 'scene-storage',
        partialize: (state) => ({
          currentScene: state.currentScene,
        }),
      }
    ),
    { name: 'SceneStore' }
  )
);

export default useSceneStore;