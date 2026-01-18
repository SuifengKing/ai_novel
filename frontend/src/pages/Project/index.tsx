import React, { useEffect, useState } from 'react';
import { useParams, useNavigate, Outlet } from 'react-router-dom';
import { Save, History } from 'lucide-react';
import { Header } from '@/components/layout/Header';
import { Sidebar } from '@/components/layout/Sidebar';
import { Footer } from '@/components/layout/Footer';
import { Button } from '@/components/common/Button';
import { useProjectStore } from '@/stores/projectStore';
import { ROUTES } from '@/constants/routes';
import type { MenuItem } from '@/types';

/**
 * 项目详情页布局组件
 */
export const ProjectLayout: React.FC = () => {
  const { projectId } = useParams<{ projectId: string }>();
  const navigate = useNavigate();
  const { currentProject, fetchProject } = useProjectStore();
  const [activeMenu, setActiveMenu] = useState('basic-info');

  // 项目菜单项
  const projectMenuItems: MenuItem[] = [
    { id: 'basic-info', label: '基础信息', icon: <span>📋</span>, path: ROUTES.PROJECT_BASIC_INFO(Number(projectId)) },
    { id: 'worldview', label: '世界观', icon: <span>🌍</span>, path: ROUTES.PROJECT_WORLDVIEW(Number(projectId)) },
    { id: 'character', label: '角色', icon: <span>👥</span>, path: ROUTES.PROJECT_CHARACTER(Number(projectId)) },
    { id: 'scene', label: '场景', icon: <span>🏞️</span>, path: ROUTES.PROJECT_SCENE(Number(projectId)) },
    { id: 'outline', label: '大纲', icon: <span>📝</span>, path: ROUTES.PROJECT_OUTLINE(Number(projectId)) },
    { id: 'detailed-outline', label: '细纲', icon: <span>📄</span>, path: ROUTES.PROJECT_DETAILED_OUTLINE(Number(projectId)) },
    { id: 'chapter', label: '章节', icon: <span>📖</span>, path: ROUTES.PROJECT_CHAPTER(Number(projectId)) },
    { id: 'project-settings', label: '项目设置', icon: <span>⚙️</span>, path: ROUTES.PROJECT_SETTINGS(Number(projectId)) },
  ];

  // 加载项目详情
  useEffect(() => {
    if (projectId) {
      fetchProject(Number(projectId));
    }
  }, [projectId, fetchProject]);

  // 处理返回
  const handleBack = () => {
    navigate(ROUTES.HOME);
  };

  // 处理菜单点击
  const handleMenuClick = (menuId: string) => {
    setActiveMenu(menuId);
    const menuItem = projectMenuItems.find((item) => item.id === menuId);
    if (menuItem) {
      navigate(menuItem.path);
    }
  };

  // 处理保存
  const handleSave = () => {
    // TODO: 实现保存逻辑
    alert('保存功能待实现');
  };

  // 处理历史版本
  const handleHistory = () => {
    // TODO: 实现历史版本功能
    alert('历史版本功能待实现');
  };

  if (!currentProject) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-gray-500">加载中...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* 顶部项目信息栏 */}
      <Header
        title={currentProject.name}
        showBackButton
        onBackClick={handleBack}
      />

      <div className="flex pt-16 pb-12">
        {/* 左侧项目菜单 */}
        <Sidebar
          menuItems={projectMenuItems}
          activeMenu={activeMenu}
          onMenuClick={handleMenuClick}
          showProjectMenu={false}
        />

        {/* 中间主要内容区 */}
        <main className="flex-1 ml-64 p-8">
          {/* 操作按钮栏 */}
          <div className="flex items-center justify-between mb-6">
            <div className="flex items-center gap-3">
              <Button
                variant="primary"
                icon={<Save className="w-5 h-5" />}
                onClick={handleSave}
              >
                保存
              </Button>
              <Button
                variant="ghost"
                icon={<History className="w-5 h-5" />}
                onClick={handleHistory}
              >
                历史版本
              </Button>
            </div>
          </div>

          {/* 子路由内容 */}
          <Outlet />
        </main>

        {/* 右侧AI辅助面板 */}
        <aside className="w-80 bg-white border-l border-gray-200 dark:border-gray-700 dark:bg-gray-800 p-6">
          <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">AI 辅助</h3>
          <div className="space-y-4">
            <Button
              variant="primary"
              fullWidth
              onClick={() => {
                // TODO: 实现AI生成功能
                alert('AI生成功能开发中...');
              }}
            >
              AI 生成
            </Button>
            <Button
              variant="secondary"
              fullWidth
              onClick={() => {
                // TODO: 实现AI润色功能
                alert('AI润色功能开发中...');
              }}
            >
              AI 润色
            </Button>
            <Button
              variant="ghost"
              fullWidth
              onClick={() => {
                // TODO: 实现AI建议功能
                alert('AI建议功能开发中...');
              }}
            >
              AI 建议
            </Button>
          </div>

          {/* AI使用提示 */}
          <div className="mt-8 p-4 bg-blue-50 dark:bg-blue-900/20 rounded-lg">
            <h4 className="text-sm font-semibold text-blue-900 dark:text-blue-300 mb-2">💡 使用提示</h4>
            <p className="text-sm text-blue-700 dark:text-blue-300">
              点击上方按钮可以使用AI功能辅助您的创作。AI会根据当前上下文提供智能建议。
            </p>
          </div>
        </aside>
      </div>

      <Footer />
    </div>
  );
};

export default ProjectLayout;