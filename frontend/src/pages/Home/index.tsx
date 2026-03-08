import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Plus, Search, Filter, FolderOpen, Book, Settings, Lightbulb, Sparkles, Calendar, BookOpen as BookOpenIcon } from 'lucide-react';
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
    { id: 'home', label: '首页', icon: <span className="text-xl">🏠</span>, path: ROUTES.HOME },
    { id: 'inspiration', label: '灵感生成器', icon: <span className="text-xl">💡</span>, path: ROUTES.INSPIRATION },
    { id: 'ai-chat', label: 'AI对话', icon: <span className="text-xl">💬</span>, path: ROUTES.AI_CHAT },
    { id: 'role-templates', label: '角色模板', icon: <span className="text-xl">🎭</span>, path: ROUTES.ROLE_TEMPLATES },
    { id: 'settings', label: '设置', icon: <span className="text-xl">⚙️</span>, path: ROUTES.SETTINGS },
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
    } else if (menuId === 'role-templates') {
      navigate(ROUTES.ROLE_TEMPLATES);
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

  // 根据项目类型获取渐变色
  const getGenreGradient = (genre?: string) => {
    const gradients: Record<string, string> = {
      '玄幻': 'from-purple-500 to-pink-500',
      '都市': 'from-blue-500 to-cyan-500',
      '科幻': 'from-indigo-500 to-purple-500',
      '武侠': 'from-amber-500 to-orange-500',
      '仙侠': 'from-emerald-500 to-teal-500',
      '历史': 'from-red-500 to-rose-500',
      '军事': 'from-gray-500 to-slate-500',
      '游戏': 'from-green-500 to-emerald-500',
      '灵异': 'from-violet-500 to-purple-500',
    };
    return gradients[genre || ''] || 'from-blue-500 to-purple-500';
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-purple-50 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900">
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
            <div className="flex items-center gap-3 mb-2">
              <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg shadow-lg shadow-blue-500/25">
                <FolderOpen className="w-6 h-6 text-white" />
              </div>
              <h1 className="text-3xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-400 dark:to-purple-400 bg-clip-text text-transparent">
                我的项目
              </h1>
            </div>
            <p className="text-gray-600 dark:text-gray-400 ml-11">管理您的小说创作项目</p>
          </div>

          {/* 操作栏 */}
          <div className="flex items-center justify-between mb-8">
            <div className="flex items-center gap-4 flex-1">
              {/* 搜索框 */}
              <div className="relative flex-1 max-w-md">
                <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" />
                <Input
                  type="text"
                  placeholder="搜索项目..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="pl-12 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-gray-200/50 dark:border-gray-700/50 focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                />
              </div>

              {/* 筛选按钮 */}
              <Button 
                variant="ghost" 
                icon={<Filter className="w-5 h-5" />}
                className="text-gray-600 dark:text-gray-300 hover:text-blue-600 dark:hover:text-blue-400 hover:bg-blue-50 dark:hover:bg-gray-700"
              >
                筛选
              </Button>
            </div>

            {/* 创建项目按钮 */}
            <Button
              variant="primary"
              icon={<Plus className="w-5 h-5" />}
              onClick={() => setShowCreateModal(true)}
              className="bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600 shadow-lg shadow-blue-500/25"
            >
              创建新项目
            </Button>
          </div>

          {/* 项目列表 */}
          {loading ? (
            <Loading />
          ) : filteredProjects.length === 0 ? (
            <div className="text-center py-20">
              <div className="relative inline-block mb-6">
                <div className="absolute inset-0 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full blur-2xl opacity-20 animate-pulse"></div>
                <div className="relative bg-gradient-to-br from-blue-100 to-purple-100 dark:from-blue-900/30 dark:to-purple-900/30 rounded-full p-8">
                  <BookOpenIcon className="w-16 h-16 text-blue-500 dark:text-blue-400" />
                </div>
              </div>
              <h3 className="text-2xl font-semibold text-gray-700 dark:text-gray-200 mb-2">
                {searchTerm ? '未找到匹配的项目' : '还没有项目'}
              </h3>
              <p className="text-gray-500 dark:text-gray-400 mb-8">
                {searchTerm ? '尝试其他搜索词' : '创建您的第一个小说项目开始创作吧'}
              </p>
              {!searchTerm && (
                <Button
                  variant="primary"
                  icon={<Plus className="w-5 h-5" />}
                  onClick={() => setShowCreateModal(true)}
                  className="bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600 shadow-lg shadow-blue-500/25"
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
                  className="group cursor-pointer bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-lg hover:shadow-2xl hover:shadow-blue-500/25 transition-all duration-300 transform hover:-translate-y-1 hover:scale-[1.02]"
                  onClick={() => handleProjectClick(project)}
                >
                  <div className="p-6">
                    {/* 项目图标和标题 */}
                    <div className="flex items-start justify-between mb-4">
                      <div className="flex items-center gap-3 flex-1">
                        <div className={`p-2.5 bg-gradient-to-r ${getGenreGradient(project.genre)} rounded-lg shadow-md group-hover:shadow-lg transition-shadow`}>
                          <Sparkles className="w-5 h-5 text-white" />
                        </div>
                        <div className="flex-1 min-w-0">
                          <h3 className="text-xl font-bold text-gray-900 dark:text-white truncate group-hover:text-blue-600 dark:group-hover:text-blue-400 transition-colors">
                            {project.name}
                          </h3>
                        </div>
                      </div>
                    </div>

                    {/* 类型标签 */}
                    {project.genre && (
                      <div className="mb-4">
                        <span className={`inline-flex items-center gap-1.5 px-3 py-1 text-xs font-semibold text-white bg-gradient-to-r ${getGenreGradient(project.genre)} rounded-full shadow-md`}>
                          {project.genre}
                        </span>
                      </div>
                    )}

                    {/* 描述 */}
                    {project.description && (
                      <p className="text-gray-600 dark:text-gray-300 text-sm mb-4 line-clamp-2 leading-relaxed">
                        {project.description}
                      </p>
                    )}

                    {/* 底部信息 */}
                    <div className="flex items-center gap-4 text-xs text-gray-500 dark:text-gray-400 pt-4 border-t border-gray-200/50 dark:border-gray-700/50">
                      <div className="flex items-center gap-1.5">
                        <Calendar className="w-3.5 h-3.5" />
                        <span>创建于 {new Date(project.created_at).toLocaleDateString('zh-CN')}</span>
                      </div>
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
        <div className="fixed inset-0 bg-black/60 backdrop-blur-sm flex items-center justify-center z-50 p-4">
          <Card className="w-full max-w-md bg-white/95 dark:bg-gray-800/95 backdrop-blur-md border-0 shadow-2xl">
            <div className="p-6">
              <div className="flex items-center gap-3 mb-6">
                <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg">
                  <Plus className="w-5 h-5 text-white" />
                </div>
                <h2 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-400 dark:to-purple-400 bg-clip-text text-transparent">
                  创建新项目
                </h2>
              </div>

              <div className="space-y-5">
                <div>
                  <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
                    项目名称 <span className="text-red-500">*</span>
                  </label>
                  <Input
                    type="text"
                    placeholder="输入项目名称"
                    value={newProjectName}
                    onChange={(e) => setNewProjectName(e.target.value)}
                    className="bg-gray-50 dark:bg-gray-900 border-gray-200 dark:border-gray-700 focus:ring-2 focus:ring-blue-500"
                  />
                </div>

                <div>
                  <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
                    项目描述
                  </label>
                  <textarea
                    className="w-full px-4 py-3 border border-gray-200 dark:border-gray-700 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none bg-gray-50 dark:bg-gray-900 text-gray-900 dark:text-white placeholder-gray-400 dark:placeholder-gray-500"
                    rows={4}
                    placeholder="输入项目描述（可选）"
                    value={newProjectDescription}
                    onChange={(e) => setNewProjectDescription(e.target.value)}
                  />
                </div>
              </div>

              <div className="flex justify-end gap-3 mt-8">
                <Button 
                  variant="text" 
                  onClick={() => setShowCreateModal(false)}
                  className="text-gray-600 dark:text-gray-300 hover:text-gray-900 dark:hover:text-white"
                >
                  取消
                </Button>
                <Button 
                  variant="primary" 
                  onClick={handleCreateProject}
                  className="bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600 shadow-lg shadow-blue-500/25"
                >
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