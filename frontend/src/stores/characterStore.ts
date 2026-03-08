/* eslint-disable @typescript-eslint/no-unused-vars */
import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';
import type { Character, CreateCharacterData } from '@/types';

/**
 * 角色状态管理
 */
interface CharacterState {
  characters: Character[];
  currentCharacter: Character | null;
  loading: boolean;
  error: string | null;

  // 操作
  fetchCharacters: (projectId: number) => Promise<void>;
  fetchCharacter: (id: number) => Promise<void>;
  createCharacter: (projectId: number, data: Partial<Character>) => Promise<Character>;
  updateCharacter: (id: number, data: Partial<Character>) => Promise<void>;
  deleteCharacter: (id: number) => Promise<void>;
  setCurrentCharacter: (character: Character | null) => void;
  clearError: () => void;
}

export const useCharacterStore = create<CharacterState>()(
  devtools(
    persist(
      (set, get) => ({
        // 初始状态
        characters: [],
        currentCharacter: null,
        loading: false,
        error: null,

        // 获取角色列表
        fetchCharacters: async (projectId: number) => {
          set({ loading: true, error: null });
          try {
            const { characterService } = await import('@/services/characterService');
            const characters = await characterService.getCharacters(projectId);
            set({ characters, loading: false });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '获取角色列表失败';
            set({ error: errorMessage, loading: false });
          }
        },

        // 获取角色详情
        fetchCharacter: async (id: number) => {
          set({ loading: true, error: null });
          try {
            const { characterService } = await import('@/services/characterService');
            const character = await characterService.getCharacter(id);
            set({ currentCharacter: character, loading: false });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '获取角色详情失败';
            set({ error: errorMessage, loading: false });
          }
        },

        // 创建角色
        createCharacter: async (projectId: number, data: Partial<Character>) => {
          set({ loading: true, error: null });
          try {
            const { characterService } = await import('@/services/characterService');
            const newCharacter = await characterService.createCharacter(projectId, data as CreateCharacterData);
            set({ characters: [...get().characters, newCharacter], loading: false });
            return newCharacter;
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '创建角色失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 更新角色
        updateCharacter: async (id: number, data: Partial<Character>) => {
          set({ loading: true, error: null });
          try {
            const { characterService } = await import('@/services/characterService');
            const updatedCharacter = await characterService.updateCharacter(id, data);
            set({
              characters: get().characters.map(c => c.id === id ? updatedCharacter : c),
              currentCharacter: get().currentCharacter?.id === id ? updatedCharacter : get().currentCharacter,
              loading: false
            });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '更新角色失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 删除角色
        deleteCharacter: async (id: number) => {
          set({ loading: true, error: null });
          try {
            const { characterService } = await import('@/services/characterService');
            await characterService.deleteCharacter(id);
            set({
              characters: get().characters.filter(c => c.id !== id),
              currentCharacter: get().currentCharacter?.id === id ? null : get().currentCharacter,
              loading: false
            });
          } catch (error: unknown) {
            const errorMessage = error instanceof Error ? error.message : '删除角色失败';
            set({ error: errorMessage, loading: false });
            throw error;
          }
        },

        // 设置当前角色
        setCurrentCharacter: (character: Character | null) => {
          set({ currentCharacter: character });
        },

        // 清除错误
        clearError: () => {
          set({ error: null });
        },
      }),
      {
        name: 'character-storage',
        partialize: (state) => ({
          currentCharacter: state.currentCharacter,
        }),
      }
    ),
    { name: 'CharacterStore' }
  )
);

export default useCharacterStore;