import { useEffect } from 'react';
import { useProjectStore } from '@/stores/projectStore';

/**
 * 项目Hook
 *
 * @param projectId - 项目ID（可选）
 * @returns { project, loading, error, updateProject }
 * @property project - 当前项目
 * @property loading - 加载状态
 * @property error - 错误信息
 * @property updateProject - 更新项目函数
 */
export function useProject(projectId?: number) {
  const {
    currentProject,
    loading,
    error,
    fetchProject,
    updateProject,
  } = useProjectStore();

  // 当projectId变化时，获取项目详情
  useEffect(() => {
    if (projectId) {
      fetchProject(projectId);
    }
  }, [projectId, fetchProject]);

  return {
    project: currentProject,
    loading,
    error,
    updateProject,
  };
}

export default useProject;