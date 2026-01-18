import React from 'react';
import { clsx, type ClassValue } from 'clsx';
import { twMerge } from 'tailwind-merge';
import { ChevronLeft, ChevronRight, FolderOpen, Globe, Users, Map, FileText, Book, Settings } from 'lucide-react';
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
        'fixed left-0 top-16 bottom-0 bg-white border-r border-gray-200 z-30 transition-all duration-300',
        sidebarCollapsed ? 'w-16' : 'w-64'
      )}
    >
      <div className="h-full flex flex-col">
        {/* 折叠按钮 */}
        <div className="p-4 border-b border-gray-200">
          <button
            onClick={toggleSidebar}
            className="w-full flex items-center justify-center p-2 text-gray-600 hover:text-gray-900 hover:bg-gray-100 rounded-lg transition-colors"
            aria-label={sidebarCollapsed ? '展开侧边栏' : '折叠侧边栏'}
          >
            {sidebarCollapsed ? (
              <ChevronRight className="w-5 h-5" />
            ) : (
              <ChevronLeft className="w-5 h-5" />
            )}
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
                    'w-full flex items-center gap-3 px-3 py-2 rounded-lg transition-colors',
                    activeMenu === item.id
                      ? 'bg-blue-50 text-blue-700'
                      : 'text-gray-700 hover:bg-gray-100'
                  )}
                  aria-label={item.label}
                  aria-current={activeMenu === item.id ? 'page' : undefined}
                >
                  <span className="flex-shrink-0">{item.icon}</span>
                  {!sidebarCollapsed && <span className="font-medium">{item.label}</span>}
                </button>
              </li>
            ))}
          </ul>

          {/* 项目菜单 */}
          {showProjectMenu && (
            <>
              {!sidebarCollapsed && (
                <div className="px-4 py-2 text-xs font-semibold text-gray-500 uppercase">
                  项目
                </div>
              )}
              <ul className="space-y-1 px-2">
                {projectMenuItems.map((item) => (
                  <li key={item.id}>
                    <button
                      onClick={() => onProjectMenuClick?.(item.id)}
                      className={cn(
                        'w-full flex items-center gap-3 px-3 py-2 rounded-lg transition-colors',
                        activeProjectMenu === item.id
                          ? 'bg-blue-50 text-blue-700'
                          : 'text-gray-700 hover:bg-gray-100'
                      )}
                      aria-label={item.label}
                      aria-current={activeProjectMenu === item.id ? 'page' : undefined}
                    >
                      <span className="flex-shrink-0">{item.icon}</span>
                      {!sidebarCollapsed && <span className="font-medium">{item.label}</span>}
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