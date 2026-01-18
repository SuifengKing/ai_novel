import React from 'react';
import { Moon, Sun } from 'lucide-react';
import { Button } from '@/components/common/Button';
import { Card } from '@/components/common/Card';

export interface ThemeSettingsProps {
  theme: 'light' | 'dark' | 'auto';
  onThemeChange: (theme: 'light' | 'dark' | 'auto') => void;
}

export const Theme: React.FC<ThemeSettingsProps> = ({ theme, onThemeChange }) => {
  const themes = [
    {
      value: 'light',
      label: '亮色',
      icon: <Sun className='w-5 h-5' />,
      description: '使用明亮的主题',
    },
    {
      value: 'dark',
      label: '暗色',
      icon: <Moon className='w-5 h-5' />,
      description: '使用深色的主题',
    },
    {
      value: 'auto',
      label: '自动',
      icon: '??',
      description: '根据系统设置自动切换',
    },
  ];

  return (
    <div className='space-y-4'>
      <h3 className='text-lg font-semibold text-gray-900 dark:text-white'>
        主题设置
      </h3>

      <div className='space-y-2'>
        {themes.map((t) => (
          <button
            key={t.value}
            className={w-full px-4 py-3 rounded-lg text-left transition-colors flex items-center gap-3 }
            onClick={() => onThemeChange(t.value as 'light' | 'dark' | 'auto')}
          >
            <span className='text-xl'>{t.icon}</span>
            <div className='flex-1'>
              <div className='font-medium'>{t.label}</div>
              <div className={	ext-sm mt-1 }>
                {t.description}
              </div>
            </div>
          </button>
        ))}
      </div>

      <Card className='p-4'>
        <h4 className='text-sm font-medium text-gray-900 dark:text-white mb-2'>
          预览
        </h4>
        <div className='grid grid-cols-2 gap-4'>
          <div className='p-4 bg-gray-100 dark:bg-gray-800 rounded-lg'>
            <div className='text-sm font-medium text-gray-900 dark:text-white mb-2'>
              亮色主题
            </div>
            <div className='text-xs text-gray-600 dark:text-gray-400'>
              这是亮色主题的示例文本
            </div>
          </div>
          <div className='p-4 bg-gray-800 dark:bg-gray-200 rounded-lg'>
            <div className='text-sm font-medium text-white dark:text-gray-900 mb-2'>
              暗色主题
            </div>
            <div className='text-xs text-gray-400 dark:text-gray-600'>
              这是暗色主题的示例文本
            </div>
          </div>
        </div>
      </Card>
    </div>
  );
};

export default Theme;
