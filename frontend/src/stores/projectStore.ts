import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';
import type { Project, CreateProjectData, UpdateProjectData, QueryParams } from '@/types';

/**
 * 项目Store状态接口
 */
interface ProjectState {
  // 状态
  projects: Project[];
  currentProject: Project | null;
  loading: boolean;
  error: string | null;

  // 操作
  fetchProjects: (params?: QueryParams) => Promise<void>;
  fetchProject: (id: number) => Promise<void>;
  createProject: (data: CreateProjectData) => Promise<Project>;
  updateProject: (id: number, data: UpdateProjectData) => Promise<void>;
  deleteProject: (id: number) => Promise<void>;
  setCurrentProject: (project: Project | null) => void;
  clearError: () => void;
}

/**
 * 项目Store
 */
export const useProjectStore = create<ProjectState>()(
  devtools(
    persist(
      (set) => ({
        // 初始状态
        projects: [],
        currentProject: null,
        loading: false,
        error: null,

        // 获取项目列表
        fetchProjects: async (/* params */) => {
          set({ loading: true, error: null });
          try {
            // TODO: 实现API调用
            // const response = await projectService.getProjects(params);
            // set({ projects: response.data.items, loading: false });
            set({ loading: false });
          } catch (error: unknown) {
            set({ error: error instanceof Error ? error.message : 'Unknown error', loading: false });
          }
        },

        // 获取项目详情
        fetchProject: async (/* id */) => {
          set({ loading: true, error: null });
          try {
            // TODO: 实现API调用
            // const response = await projectService.getProject(id);
            // set({ currentProject: response.data, loading: false });
            set({ loading: false });
          } catch (error: unknown) {
            set({ error: error instanceof Error ? error.message : 'Unknown error', loading: false });
          }
        },

        // 创建项目
        createProject: async (/* data */) => {
          set({ loading: true, error: null });
          try {
            // TODO: 实现API调用
            // const response = await projectService.createProject(data);
            // set({
            //   projects: [...get().projects, response.data],
            //   loading: false
            // });
            // return response.data;
            set({ loading: false });
            throw new Error('Not implemented');
          } catch (error: unknown) {
            set({ error: error instanceof Error ? error.message : 'Unknown error', loading: false });
            throw error;
          }
        },

        // 更新项目
        updateProject: async (/* id, data */) => {
          set({ loading: true, error: null });
          try {
            // TODO: 实现API调用
            // const response = await projectService.updateProject(id, data);
            // set({
            //   projects: get().projects.map(p =>
            //     p.id === id ? response.data : p
            //   ),
            //   currentProject: get().currentProject?.id === id
            //     ? response.data
            //     : get().currentProject,
            //   loading: false,
            // });
            set({ loading: false });
          } catch (error: unknown) {
            set({ error: error instanceof Error ? error.message : 'Unknown error', loading: false });
            throw error;
          }
        },

        // 删除项目
        deleteProject: async (/* id */) => {
          set({ loading: true, error: null });
          try {
            // TODO: 实现API调用
            // await projectService.deleteProject(id);
            // set({
            //   projects: get().projects.filter(p => p.id !== id),
            //   loading: false,
            // });
            set({ loading: false });
          } catch (error: unknown) {
            set({ error: error instanceof Error ? error.message : 'Unknown error', loading: false });
            throw error;
          }
        },

        // 设置当前项目
        setCurrentProject: (project) => {
          set({ currentProject: project });
        },

        // 清除错误
        clearError: () => {
          set({ error: null });
        },
      }),
      {
        name: 'project-storage',
        partialize: (state) => ({
          currentProject: state.currentProject,
        }),
      }
    ),
    { name: 'ProjectStore' }
  )
);