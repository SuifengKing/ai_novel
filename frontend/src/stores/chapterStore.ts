/* eslint-disable @typescript-eslint/no-unused-vars */
import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';
import type { Chapter } from '@/types';
import { chapterService } from '@/services/chapterService';

/**
 * 章节状态管理
 */
interface ChapterState {
  chapters: Chapter[];
  currentChapter: Chapter | null;
  loading: boolean;
  error: string | null;

  // 操作
  fetchChapters: (projectId: number) => Promise<void>;
  fetchChapter: (id: number) => Promise<void>;
  createChapter: (projectId: number, data: Partial<Chapter>) => Promise<Chapter>;
  updateChapter: (id: number, data: Partial<Chapter>) => Promise<void>;
  deleteChapter: (id: number) => Promise<void>;
  setCurrentChapter: (chapter: Chapter | null) => void;
  clearError: () => void;
}

export const useChapterStore = create<ChapterState>()(
  devtools(
    persist(
      (set, get) => ({
        // 初始状态
        chapters: [],
        currentChapter: null,
        loading: false,
        error: null,

        // 获取章节列表
        fetchChapters: async (projectId: number) => {
          set({ loading: true, error: null });
          try {
            const chapters = await chapterService.getChapters(projectId);
            set({ chapters, loading: false });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '获取章节列表失败';
            set({ error: errorMessage, loading: false });
          }
        },

        // 获取章节详情
        fetchChapter: async (id: number) => {
          set({ loading: true, error: null });
          try {
            const chapter = await chapterService.getChapter(id);
            set({ currentChapter: chapter, loading: false });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '获取章节详情失败';
            set({ error: errorMessage, loading: false });
          }
        },

        // 创建章节
        createChapter: async (projectId: number, data: Partial<Chapter>) => {
          set({ loading: true, error: null });
          try {
            const newChapter = await chapterService.createChapter(projectId, data);
            set({ chapters: [...get().chapters, newChapter], loading: false });
            return newChapter;
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '创建章节失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 更新章节
        updateChapter: async (id: number, data: Partial<Chapter>) => {
          set({ loading: true, error: null });
          try {
            const updatedChapter = await chapterService.updateChapter(id, data);
            set({
              chapters: get().chapters.map((c) => (c.id === id ? updatedChapter : c)),
              currentChapter: get().currentChapter?.id === id ? updatedChapter : get().currentChapter,
              loading: false,
            });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '更新章节失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 删除章节
        deleteChapter: async (id: number) => {
          set({ loading: true, error: null });
          try {
            await chapterService.deleteChapter(id);
            set({
              chapters: get().chapters.filter((c) => c.id !== id),
              currentChapter: get().currentChapter?.id === id ? null : get().currentChapter,
              loading: false,
            });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '删除章节失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 设置当前章节
        setCurrentChapter: (chapter: Chapter | null) => {
          set({ currentChapter: chapter });
        },

        // 清除错误
        clearError: () => {
          set({ error: null });
        },
      }),
      {
        name: 'chapter-storage',
        partialize: (state) => ({
          currentChapter: state.currentChapter,
        }),
      }
    ),
    { name: 'ChapterStore' }
  )
);

export default useChapterStore;