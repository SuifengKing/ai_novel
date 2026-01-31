import React from 'react';
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';
import { ChevronLeft, ChevronRight, FolderOpen, Globe, Users, Map, FileText, Book, Settings, Sparkles } from 'lucide-react';
import { useUIStore } from '@/stores/uiStore';

/**
 * 工具函数：合并类名
 */
function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

/**
 * 菜单项类型
 */
interface MenuItem {
  id: string;
  label: string;
  icon: React.ReactNode;
  path: string;
}

/**
 * Sidebar组件属性
 */
interface SidebarProps {
  menuItems: MenuItem[];
  activeMenu: string;
  onMenuClick: (menuId: string) => void;
  projectMenuItems?: MenuItem[];
  activeProjectMenu?: string;
  onProjectMenuClick?: (menuId: string) => void;
  showProjectMenu?: boolean;
}

/**
 * 全局菜单项
 */
const globalMenuItems: MenuItem[] = [
  { id: 'home', label: '首页', icon: <FolderOpen className="w-5 h-5" />, path: '/' },
  { id: 'ai-chat', label: 'AI对话', icon: <Book className="w-5 h-5" />, path: '/ai/chat' },
  { id: 'settings', label: '设置', icon: <Settings className="w-5 h-5" />, path: '/settings' },
];

/**
 * 项目菜单项
 */
const projectMenuItemsDefault: MenuItem[] = [
  { id: 'basic-info', label: '基础信息', icon: <FolderOpen className="w-5 h-5" />, path: '/project/basic-info' },
  { id: 'worldview', label: '世界观', icon: <Globe className="w-5 h-5" />, path: '/project/worldview' },
  { id: 'character', label: '角色', icon: <Users className="w-5 h-5" />, path: '/project/character' },
  { id: 'scene', label: '场景', icon: <Map className="w-5 h-5" />, path: '/project/scene' },
  { id: 'outline', label: '大纲', icon: <FileText className="w-5 h-5" />, path: '/project/outline' },
  { id: 'detailed-outline', label: '细纲', icon: <Book className="w-5 h-5" />, path: '/project/detailed-outline' },
  { id: 'chapter', label: '章节', icon: <Book className="w-5 h-5" />, path: '/project/chapter' },
  { id: 'project-settings', label: '项目设置', icon: <Settings className="w-5 h-5" />, path: '/project/settings' },
];

/**
 * Sidebar组件
 *
 * @param menuItems - 菜单项
 * @param activeMenu - 当前激活的菜单
 * @param onMenuClick - 菜单点击回调
 * @param projectMenuItems - 项目菜单项
 * @param activeProjectMenu - 当前激活的项目菜单
 * @param onProjectMenuClick - 项目菜单点击回调
 * @param showProjectMenu - 是否显示项目菜单
 */
export const Sidebar: React.FC<SidebarProps> = ({
  menuItems = globalMenuItems,
  activeMenu,
  onMenuClick,
  projectMenuItems = projectMenuItemsDefault,
  activeProjectMenu,
  onProjectMenuClick,
  showProjectMenu = false,
}) => {
  const { sidebarCollapsed, toggleSidebar } = useUIStore();

  return (
    <aside
      className={cn(
        'fixed left-0 top-16 bottom-0 bg-white/80 dark:bg-gray-800/80 backdrop-blur-md border-r border-gray-200/50 dark:border-gray-700/50 z-30 transition-all duration-300',
        sidebarCollapsed ? 'w-16' : 'w-64'
      )}
    >
      <div className="h-full flex flex-col">
        {/* 折叠按钮 */}
        <div className="p-4 border-b border-gray-200/50 dark:border-gray-700/50">
          <button
            onClick={toggleSidebar}
            className="w-full flex items-center justify-center p-2 text-gray-600 dark:text-gray-400 hover:text-blue-600 dark:hover:text-blue-400 hover:bg-gradient-to-r hover:from-blue-50 hover:to-purple-50 dark:hover:from-gray-700 dark:hover:to-gray-700 rounded-lg transition-all duration-200 group"
            aria-label={sidebarCollapsed ? '展开侧边栏' : '折叠侧边栏'}
          >
            <div className="relative">
              {sidebarCollapsed ? (
                <ChevronRight className="w-5 h-5 group-hover:translate-x-0.5 transition-transform" />
              ) : (
                <ChevronLeft className="w-5 h-5 group-hover:-translate-x-0.5 transition-transform" />
              )}
            </div>
          </button>
        </div>

        {/* 全局菜单 */}
        <nav className="flex-1 overflow-y-auto py-4">
          <ul className="space-y-1 px-2">
            {menuItems.map((item) => (
              <li key={item.id}>
                <button
                  onClick={() => onMenuClick(item.id)}
                  className={cn(
                    'w-full flex items-center gap-3 px-3 py-2.5 rounded-lg transition-all duration-200 relative overflow-hidden group',
                    activeMenu === item.id
                      ? 'bg-gradient-to-r from-blue-500 to-purple-500 text-white shadow-lg shadow-blue-500/25'
                      : 'text-gray-700 dark:text-gray-300 hover:bg-gradient-to-r hover:from-blue-50 hover:to-purple-50 dark:hover:from-gray-700 dark:hover:to-gray-700 hover:shadow-md'
                  )}
                  aria-label={item.label}
                  aria-current={activeMenu === item.id ? 'page' : undefined}
                >
                  {activeMenu === item.id && (
                    <div className="absolute inset-0 bg-gradient-to-r from-blue-500 to-purple-500 opacity-100"></div>
                  )}
                  <span className={cn(
                    'flex-shrink-0 relative z-10 transition-transform duration-200',
                    activeMenu === item.id ? 'text-white' : 'text-gray-500 dark:text-gray-400 group-hover:text-blue-600 dark:group-hover:text-blue-400 group-hover:scale-110'
                  )}>
                    {item.icon}
                  </span>
                  {!sidebarCollapsed && (
                    <span className={cn(
                      'font-medium relative z-10 transition-all duration-200',
                      activeMenu === item.id ? 'text-white' : 'text-gray-700 dark:text-gray-300 group-hover:text-blue-600 dark:group-hover:text-blue-400'
                    )}>
                      {item.label}
                    </span>
                  )}
                </button>
              </li>
            ))}
          </ul>

          {/* 项目菜单 */}
          {showProjectMenu && (
            <>
              {!sidebarCollapsed && (
                <div className="px-4 py-3 mt-4 mb-2">
                  <div className="flex items-center gap-2 text-xs font-semibold text-gray-500 dark:text-gray-400 uppercase tracking-wider">
                    <Sparkles className="w-3.5 h-3.5" />
                    项目创作
                  </div>
                </div>
              )}
              <ul className="space-y-1 px-2">
                {projectMenuItems.map((item) => (
                  <li key={item.id}>
                    <button
                      onClick={() => onProjectMenuClick?.(item.id)}
                      className={cn(
                        'w-full flex items-center gap-3 px-3 py-2.5 rounded-lg transition-all duration-200 relative overflow-hidden group',
                        activeProjectMenu === item.id
                          ? 'bg-gradient-to-r from-purple-500 to-pink-500 text-white shadow-lg shadow-purple-500/25'
                          : 'text-gray-700 dark:text-gray-300 hover:bg-gradient-to-r hover:from-purple-50 hover:to-pink-50 dark:hover:from-gray-700 dark:hover:to-gray-700 hover:shadow-md'
                      )}
                      aria-label={item.label}
                      aria-current={activeProjectMenu === item.id ? 'page' : undefined}
                    >
                      {activeProjectMenu === item.id && (
                        <div className="absolute inset-0 bg-gradient-to-r from-purple-500 to-pink-500 opacity-100"></div>
                      )}
                      <span className={cn(
                        'flex-shrink-0 relative z-10 transition-transform duration-200',
                        activeProjectMenu === item.id ? 'text-white' : 'text-gray-500 dark:text-gray-400 group-hover:text-purple-600 dark:group-hover:text-purple-400 group-hover:scale-110'
                      )}>
                        {item.icon}
                      </span>
                      {!sidebarCollapsed && (
                        <span className={cn(
                          'font-medium relative z-10 transition-all duration-200',
                          activeProjectMenu === item.id ? 'text-white' : 'text-gray-700 dark:text-gray-300 group-hover:text-purple-600 dark:group-hover:text-purple-400'
                        )}>
                          {item.label}
                        </span>
                      )}
                    </button>
                  </li>
                ))}
              </ul>
            </>
          )}
        </nav>
      </div>
    </aside>
  );
};

export default Sidebar;