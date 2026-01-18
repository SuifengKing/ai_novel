import { useState, useEffect } from 'react';

/**
 * 版本类型
 */
export interface Version {
  id: number;
  version: number;
  created_at: string;
  is_active: boolean;
}

/**
 * 版本管理Hook
 *
 * @param resourceType - 资源类型
 * @param projectId - 项目ID
 * @returns { versions, currentVersion, fetchVersions, switchVersion }
 * @property versions - 版本列表
 * @property currentVersion - 当前版本
 * @property fetchVersions - 获取版本列表
 * @property switchVersion - 切换版本
 */
export function useVersion(resourceType: string, projectId?: number) {
  const [versions, setVersions] = useState<Version[]>([]);
  const [currentVersion, setCurrentVersion] = useState<Version | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  /**
   * 获取版本列表
   */
  const fetchVersions = async (
    // eslint-disable-next-line @typescript-eslint/no-unused-vars
    _pid: number
  ) => {
    setLoading(true);
    setError(null);

    try {
      // TODO: 实现实际的API调用
      // const response = await api.get(`/api/v1/projects/${pid}/${resourceType}`);
      // setVersions(response.data.items);
      // setCurrentVersion(response.data.items.find((v: Version) => v.is_active) || null);

      // 模拟数据
      setVersions([]);
      setCurrentVersion(null);
    } catch (err: unknown) {
      const errorMessage = err instanceof Error ? err.message : '获取版本失败';
      setError(errorMessage);
    } finally {
      setLoading(false);
    }
  };

  /**
   * 切换版本
   */
  const switchVersion = async (versionId: number) => {
    try {
      // TODO: 实现实际的API调用
      // await api.put(`/api/v1/${resourceType}/${versionId}`, { is_active: true });
      setCurrentVersion(versions.find((v) => v.id === versionId) || null);
    } catch (err: unknown) {
      const errorMessage = err instanceof Error ? err.message : '切换版本失败';
      setError(errorMessage);
    }
  };

  // 当projectId变化时，获取版本列表
  useEffect(() => {
    if (projectId) {
      fetchVersions(projectId);
    }
  }, [projectId, resourceType]);

  return {
    versions,
    currentVersion,
    loading,
    error,
    fetchVersions,
    switchVersion,
  };
}

export default useVersion;