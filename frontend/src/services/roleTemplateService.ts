import api from './api';
import type {
  RoleTemplate,
  RoleTemplateListResponse,
  RoleTemplateVersionListResponse,
  CreateRoleTemplateParams,
  UpdateRoleTemplateParams,
  QueryRoleTemplateParams,
} from '@/types';

/**
 * 角色模板服务
 * 
 * 功能：
 * - 基础 CRUD 操作
 * - 版本历史管理
 * - 系统模板重置
 */
export const roleTemplateService = {
  // ==================== 基础 CRUD ====================

  /**
   * 获取角色模板列表（仅当前版本）
   */
  async getRoleTemplates(params?: QueryRoleTemplateParams): Promise<RoleTemplateListResponse> {
    const response = await api.get<RoleTemplateListResponse>('/ai/role-templates', { params });
    return response.data;
  },

  /**
   * 获取角色模板详情
   */
  async getRoleTemplate(id: number): Promise<RoleTemplate> {
    const response = await api.get<RoleTemplate>(`/ai/role-templates/${id}`);
    return response.data;
  },

  /**
   * 根据生成器类型获取默认角色模板
   */
  async getDefaultRoleTemplate(generatorType: string): Promise<RoleTemplate> {
    const response = await api.get<RoleTemplate>(`/ai/role-templates/generator/${generatorType}`);
    return response.data;
  },

  /**
   * 创建角色模板
   */
  async createRoleTemplate(params: CreateRoleTemplateParams): Promise<RoleTemplate> {
    const response = await api.post<RoleTemplate>('/ai/role-templates', params);
    return response.data;
  },

  /**
   * 更新角色模板（创建新版本）
   */
  async updateRoleTemplate(id: number, params: UpdateRoleTemplateParams): Promise<RoleTemplate> {
    const response = await api.put<RoleTemplate>(`/ai/role-templates/${id}`, params);
    return response.data;
  },

  /**
   * 删除角色模板（软删除所有版本）
   * 注意：系统模板禁止删除
   */
  async deleteRoleTemplate(id: number): Promise<void> {
    await api.delete(`/ai/role-templates/${id}`);
  },

  // ==================== 版本历史管理 ====================

  /**
   * 获取模板版本历史
   */
  async getTemplateVersions(templateId: number): Promise<RoleTemplateVersionListResponse> {
    const response = await api.get<RoleTemplateVersionListResponse>(
      `/ai/role-templates/${templateId}/versions`
    );
    return response.data;
  },

  /**
   * 回滚到指定版本
   */
  async rollbackToVersion(templateId: number): Promise<RoleTemplate> {
    const response = await api.post<RoleTemplate>(
      `/ai/role-templates/${templateId}/rollback`
    );
    return response.data;
  },

  // ==================== 系统模板管理 ====================

  /**
   * 重置系统模板为默认值
   */
  async resetSystemTemplate(templateKey: string): Promise<RoleTemplate> {
    const response = await api.post<RoleTemplate>(
      `/ai/role-templates/${templateKey}/reset`
    );
    return response.data;
  },
};

export default roleTemplateService;
