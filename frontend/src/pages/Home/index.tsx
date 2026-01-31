import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Plus, Search, Filter, FolderOpen, Book, Settings, Lightbulb } from 'lucide-react';
import { Header } from '@/components/layout/Header';
import { Sidebar } from '@/components/layout/Sidebar';
import { Footer } from '@/components/layout/Footer';
import { Button } from '@/components/common/Button';
import { Input } from '@/components/common/Input';
import { Card } from '@/components/common/Card';
import { Loading } from '@/components/common/Loading';
import { useProjectStore } from '@/stores/projectStore';
import { ROUTES } from '@/constants/routes';
import type { Project, MenuItem } from '@/types';

/**
 * 首页组件（项目列表）
 */
export const Home: React.FC = () => {
  const navigate = useNavigate();
  const { projects, loading, fetchProjects, createProject } = useProjectStore();

  const [searchTerm, setSearchTerm] = useState('');
  const [showCreateModal, setShowCreateModal] = useState(false);
  const [newProjectName, setNewProjectName] = useState('');
  const [newProjectDescription, setNewProjectDescription] = useState('');

  // 全局菜单项
  const globalMenuItems: MenuItem[] = [
    { id: 'home', label: '首页', icon: <FolderOpen className="w-5 h-5" />, path: ROUTES.HOME },
    { id: 'inspiration', label: '灵感生成器', icon: <Lightbulb className="w-5 h-5" />, path: ROUTES.INSPIRATION },
    { id: 'ai-chat', label: 'AI对话', icon: <Book className="w-5 h-5" />, path: ROUTES.AI_CHAT },
    { id: 'settings', label: '设置', icon: <Settings className="w-5 h-5" />, path: ROUTES.SETTINGS },
  ];

  // 加载项目列表
  useEffect(() => {
    fetchProjects();
  }, [fetchProjects]);

  // 处理菜单点击
  const handleMenuClick = (menuId: string) => {
    if (menuId === 'home') {
      // 已经在首页
    } else if (menuId === 'inspiration') {
      navigate(ROUTES.INSPIRATION);
    } else if (menuId === 'ai-chat') {
      navigate(ROUTES.AI_CHAT);
    } else if (menuId === 'settings') {
      navigate(ROUTES.SETTINGS);
    }
  };

  // 处理创建项目
  const handleCreateProject = async () => {
    if (!newProjectName.trim()) {
      alert('请输入项目名称');
      return;
    }

    try {
      const project = await createProject({
        name: newProjectName,
        description: newProjectDescription,
      });
      setShowCreateModal(false);
      setNewProjectName('');
      setNewProjectDescription('');
      navigate(ROUTES.PROJECT(project.id));
    } catch (error) {
      console.error('创建项目失败:', error);
      alert('创建项目失败，请重试');
    }
  };

  // 处理项目点击
  const handleProjectClick = (project: Project) => {
    navigate(ROUTES.PROJECT(project.id));
  };

  // 过滤项目
  const filteredProjects = projects.filter((project) =>
    project.name.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="min-h-screen bg-gray-50">
      <Header />

      <div className="flex pt-16 pb-12">
        <Sidebar
          menuItems={globalMenuItems}
          activeMenu="home"
          onMenuClick={handleMenuClick}
        />

        <main className="flex-1 ml-64 p-8">
          {/* 页面标题 */}
          <div className="mb-8">
            <h1 className="text-3xl font-bold text-gray-900 mb-2">我的项目</h1>
            <p className="text-gray-600">管理您的小说创作项目</p>
          </div>

          {/* 操作栏 */}
          <div className="flex items-center justify-between mb-6">
            <div className="flex items-center gap-4 flex-1">
              {/* 搜索框 */}
              <div className="relative flex-1 max-w-md">
                <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" />
                <Input
                  type="text"
                  placeholder="搜索项目..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="pl-10"
                />
              </div>

              {/* 筛选按钮 */}
              <Button variant="ghost" icon={<Filter className="w-5 h-5" />}>
                筛选
              </Button>
            </div>

            {/* 创建项目按钮 */}
            <Button
              variant="primary"
              icon={<Plus className="w-5 h-5" />}
              onClick={() => setShowCreateModal(true)}
            >
              创建新项目
            </Button>
          </div>

          {/* 项目列表 */}
          {loading ? (
            <Loading />
          ) : filteredProjects.length === 0 ? (
            <div className="text-center py-16">
              <div className="text-gray-400 text-6xl mb-4">📚</div>
              <h3 className="text-xl font-semibold text-gray-700 mb-2">
                {searchTerm ? '未找到匹配的项目' : '还没有项目'}
              </h3>
              <p className="text-gray-500 mb-6">
                {searchTerm ? '尝试其他搜索词' : '创建您的第一个小说项目开始创作吧'}
              </p>
              {!searchTerm && (
                <Button
                  variant="primary"
                  icon={<Plus className="w-5 h-5" />}
                  onClick={() => setShowCreateModal(true)}
                >
                  创建新项目
                </Button>
              )}
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {filteredProjects.map((project) => (
                <Card
                  key={project.id}
                  className="cursor-pointer hover:shadow-lg transition-shadow"
                  onClick={() => handleProjectClick(project)}
                >
                  <div className="p-6">
                    <h3 className="text-xl font-semibold text-gray-900 mb-2">
                      {project.name}
                    </h3>
                    {project.genre && (
                      <span className="inline-block px-2 py-1 text-xs font-medium bg-blue-100 text-blue-800 rounded mb-2">
                        {project.genre}
                      </span>
                    )}
                    {project.description && (
                      <p className="text-gray-600 text-sm mb-4 line-clamp-2">
                        {project.description}
                      </p>
                    )}
                    <div className="text-xs text-gray-500">
                      创建于 {new Date(project.created_at).toLocaleDateString('zh-CN')}
                    </div>
                  </div>
                </Card>
              ))}
            </div>
          )}
        </main>
      </div>

      <Footer />

      {/* 创建项目模态框 */}
      {showCreateModal && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <Card className="w-full max-w-md mx-4">
            <div className="p-6">
              <h2 className="text-2xl font-bold text-gray-900 mb-6">创建新项目</h2>

              <div className="space-y-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    项目名称 <span className="text-red-500">*</span>
                  </label>
                  <Input
                    type="text"
                    placeholder="输入项目名称"
                    value={newProjectName}
                    onChange={(e) => setNewProjectName(e.target.value)}
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    项目描述
                  </label>
                  <textarea
                    className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-600 focus:border-transparent resize-none"
                    rows={4}
                    placeholder="输入项目描述（可选）"
                    value={newProjectDescription}
                    onChange={(e) => setNewProjectDescription(e.target.value)}
                  />
                </div>
              </div>

              <div className="flex justify-end gap-3 mt-6">
                <Button variant="text" onClick={() => setShowCreateModal(false)}>
                  取消
                </Button>
                <Button variant="primary" onClick={handleCreateProject}>
                  创建
                </Button>
              </div>
            </div>
          </Card>
        </div>
      )}
    </div>
  );
};

export default Home;