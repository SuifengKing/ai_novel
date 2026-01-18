import React from 'react';
import { BookOpen, Settings, HelpCircle } from 'lucide-react';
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
    <header className="fixed top-0 left-0 right-0 h-16 bg-white border-b border-gray-200 z-40">
      <div className="h-full px-4 flex items-center justify-between">
        {/* 左侧：Logo和返回按钮 */}
        <div className="flex items-center gap-4">
          <div className="flex items-center gap-2">
            <BookOpen className="w-8 h-8 text-blue-600" />
            <span className="text-xl font-bold text-gray-900">AI小说创作工具</span>
          </div>
          {showBackButton && (
            <Button variant="ghost" size="sm" onClick={onBackClick}>
              返回
            </Button>
          )}
          {title && (
            <div className="ml-4 text-lg font-semibold text-gray-700">{title}</div>
          )}
        </div>

        {/* 右侧：操作按钮 */}
        <div className="flex items-center gap-2">
          {/* 主题切换 */}
          <Button variant="ghost" size="sm" onClick={toggleTheme}>
            {theme === 'light' ? '🌙' : '☀️'}
          </Button>

          {/* 帮助按钮 */}
          <Button variant="ghost" size="sm" icon={<HelpCircle className="w-5 h-5" />}>
            帮助
          </Button>

          {/* 设置按钮 */}
          <Button variant="ghost" size="sm" icon={<Settings className="w-5 h-5" />}>
            设置
          </Button>
        </div>
      </div>
    </header>
  );
};

export default Header;