import React, { useEffect, useState } from 'react';
import { useParams, useNavigate, Outlet, useLocation } from 'react-router-dom';
import { Save, History } from 'lucide-react';
import { Header } from '@/components/layout/Header';
import { Sidebar } from '@/components/layout/Sidebar';
import { Footer } from '@/components/layout/Footer';
import { Button } from '@/components/common/Button';
import { AIPanel } from '@/components/features/ai/AIPanel';
import { useProjectStore } from '@/stores/projectStore';
import { ROUTES } from '@/constants/routes';
import toast from '@/utils/toast';
import type { MenuItem } from '@/types';

/**
 * 项目详情页布局组件
 */
export const ProjectLayout: React.FC = () => {
  const { projectId } = useParams<{ projectId: string }>();
  const navigate = useNavigate();
  const location = useLocation();
  const { currentProject, fetchProject } = useProjectStore();

  // 根据路径获取激活的菜单项
  const getActivePageFromPath = (path: string) => {
    if (path.includes('detailed-outline')) return 'detailed-outline';
    if (path.includes('worldview')) return 'worldview';
    if (path.includes('character')) return 'character';
    if (path.includes('scene')) return 'scene';
    if (path.includes('outline')) return 'outline';
    if (path.includes('chapter')) return 'chapter';
    if (path.includes('settings')) return 'project-settings';
    return 'basic-info';
  };

  const [activeMenu, setActiveMenu] = useState(() => getActivePageFromPath(location.pathname));

  // 根据当前路由确定激活的页面
  const getActivePage = () => {
    const path = location.pathname;
    if (path.includes('detailed-outline')) return 'detailed-outline';
    if (path.includes('worldview')) return 'worldview';
    if (path.includes('character')) return 'character';
    if (path.includes('scene')) return 'scene';
    if (path.includes('outline')) return 'outline';
    if (path.includes('chapter')) return 'chapter';
    return 'basic-info';
  };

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

  // 根据路由变化更新激活的菜单
  useEffect(() => {
    setActiveMenu(getActivePageFromPath(location.pathname));
  }, [location.pathname]);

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
    toast.info('保存功能待实现');
  };

  // 处理历史版本
  const handleHistory = () => {
    // TODO: 实现历史版本功能
    toast.info('历史版本功能待实现');
  };

  // 处理AI生成
  const handleAIGenerate = () => {
    // TODO: 实现AI生成功能
    toast.info('AI生成功能开发中...');
  };

  // 处理AI润色
  const handleAIPolish = () => {
    // TODO: 实现AI润色功能
    toast.info('AI润色功能开发中...');
  };

  // 处理AI建议
  const handleAISuggest = () => {
    // TODO: 实现AI建议功能
    toast.info('AI建议功能开发中...');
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
        {projectId && (
          <AIPanel projectId={Number(projectId)} activePage={getActivePage()} />
        )}
      </div>

      <Footer />
    </div>
  );
};

export default ProjectLayout;