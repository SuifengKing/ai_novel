import React from 'react';
import { BookOpen, Settings, HelpCircle, Sparkles } from 'lucide-react';
import { Button } from '@/components/common/Button';
import { useUIStore } from '@/stores/uiStore';

/**
 * Header组件属性
 */
interface HeaderProps {
  title?: string;
  showBackButton?: boolean;
  onBackClick?: () => void;
}

/**
 * Header组件
 *
 * @param title - 标题
 * @param showBackButton - 是否显示返回按钮
 * @param onBackClick - 返回按钮点击回调
 */
export const Header: React.FC<HeaderProps> = ({
  title,
  showBackButton = false,
  onBackClick,
}) => {
  const { theme, setTheme } = useUIStore();

  const toggleTheme = () => {
    setTheme(theme === 'light' ? 'dark' : 'light');
  };

  return (
    <header className="fixed top-0 left-0 right-0 h-16 bg-gradient-to-r from-blue-50 via-purple-50 to-pink-50 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900 backdrop-blur-md border-b border-gray-200/50 dark:border-gray-700/50 z-40 shadow-sm">
      <div className="h-full px-4 flex items-center justify-between">
        {/* 左侧：Logo和返回按钮 */}
        <div className="flex items-center gap-4">
          <div className="flex items-center gap-2 group cursor-pointer">
            <div className="relative">
              <div className="absolute inset-0 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg blur opacity-20 group-hover:opacity-40 transition-opacity"></div>
              <div className="relative bg-gradient-to-r from-blue-500 to-purple-500 p-1.5 rounded-lg">
                <BookOpen className="w-6 h-6 text-white" />
              </div>
            </div>
            <div className="flex flex-col">
              <span className="text-xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-400 dark:to-purple-400 bg-clip-text text-transparent">
                AI小说创作工具
              </span>
              <span className="text-xs text-gray-500 dark:text-gray-400 flex items-center gap-1">
                <Sparkles className="w-3 h-3" />
                智能创作助手
              </span>
            </div>
          </div>
          {showBackButton && (
            <Button variant="ghost" size="sm" onClick={onBackClick} className="text-gray-600 dark:text-gray-300 hover:text-blue-600 dark:hover:text-blue-400">
              ← 返回
            </Button>
          )}
          {title && (
            <div className="ml-4 flex items-center gap-2">
              <div className="h-6 w-px bg-gray-300 dark:bg-gray-600"></div>
              <div className="text-lg font-semibold text-gray-700 dark:text-gray-200">{title}</div>
            </div>
          )}
        </div>

        {/* 右侧：操作按钮 */}
        <div className="flex items-center gap-2">
          {/* 主题切换 */}
          <Button 
            variant="ghost" 
            size="sm" 
            onClick={toggleTheme}
            className="relative overflow-hidden group"
          >
            <div className="absolute inset-0 bg-gradient-to-r from-yellow-200 to-orange-200 dark:from-blue-900 dark:to-purple-900 opacity-0 group-hover:opacity-100 transition-opacity rounded-lg"></div>
            <span className="relative z-10 text-lg">{theme === 'light' ? '🌙' : '☀️'}</span>
          </Button>

          {/* 帮助按钮 */}
          <Button 
            variant="ghost" 
            size="sm" 
            icon={<HelpCircle className="w-5 h-5" />}
            className="text-gray-600 dark:text-gray-300 hover:text-blue-600 dark:hover:text-blue-400"
          >
            帮助
          </Button>

          {/* 设置按钮 */}
          <Button 
            variant="ghost" 
            size="sm" 
            icon={<Settings className="w-5 h-5" />}
            className="text-gray-600 dark:text-gray-300 hover:text-blue-600 dark:hover:text-blue-400"
          >
            设置
          </Button>
        </div>
      </div>
    </header>
  );
};

export default Header;