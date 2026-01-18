import api from './api';
import type { Project, CreateProjectData, UpdateProjectData, QueryParams, PaginatedResponse } from '@/types';

/**
 * 项目服务
 */
export const projectService = {
  /**
   * 获取项目列表
   * @param params 查询参数
   * @returns 分页响应
   */
  getProjects: (params?: QueryParams) =>
    api.get<PaginatedResponse<Project>>('/api/v1/projects', { params }),

  /**
   * 获取项目详情
   * @param id 项目ID
   * @returns 项目数据
   */
  getProject: (id: number) => api.get<Project>(`/api/v1/projects/${id}`),

  /**
   * 创建项目
   * @param data 创建项目数据
   * @returns 创建的项目数据
   */
  createProject: (data: CreateProjectData) => api.post<Project>('/api/v1/projects', data),

  /**
   * 更新项目
   * @param id 项目ID
   * @param data 更新项目数据
   * @returns 更新后的项目数据
   */
  updateProject: (id: number, data: UpdateProjectData) =>
    api.put<Project>(`/api/v1/projects/${id}`, data),

  /**
   * 删除项目
   * @param id 项目ID
   * @returns 删除结果
   */
  deleteProject: (id: number) => api.delete(`/api/v1/projects/${id}`),
};