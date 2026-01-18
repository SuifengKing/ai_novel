import React from 'react';
import { Save, Clock, Globe } from 'lucide-react';
import { Card } from '@/components/common/Card';

export interface PreferencesProps {
  autoSave: boolean;
  autoSaveInterval: number;
  language: string;
  onAutoSaveChange: (value: boolean) => void;
  onAutoSaveIntervalChange: (value: number) => void;
  onLanguageChange: (value: string) => void;
}

export const Preferences: React.FC<PreferencesProps> = ({
  autoSave,
  autoSaveInterval,
  language,
  onAutoSaveChange,
  onAutoSaveIntervalChange,
  onLanguageChange,
}) => {
  const languages = [
    { value: 'zh-CN', label: '简体中文' },
    { value: 'zh-TW', label: '繁体中文' },
    { value: 'en', label: 'English' },
  ];

  const intervals = [
    { value: 30, label: '30秒' },
    { value: 60, label: '1分钟' },
    { value: 120, label: '2分钟' },
    { value: 300, label: '5分钟' },
  ];

  return (
    <div className='space-y-4'>
      <h3 className='text-lg font-semibold text-gray-900 dark:text-white'>
        用户偏好
      </h3>

      <Card className='p-4'>
        <div className='flex items-center justify-between'>
          <div>
            <div className='flex items-center gap-2 mb-1'>
              <Save className='w-5 h-5 text-gray-600 dark:text-gray-400' />
              <h4 className='text-sm font-medium text-gray-900 dark:text-white'>
                自动保存
              </h4>
            </div>
            <p className='text-sm text-gray-600 dark:text-gray-400'>
              编辑时自动保存内容，避免数据丢失
            </p>
          </div>
          <label className='relative inline-flex items-center cursor-pointer'>
            <input
              type='checkbox'
              className='sr-only peer'
              checked={autoSave}
              onChange={(e) => onAutoSaveChange(e.target.checked)}
            />
            <div className='w-11 h-6 bg-gray-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-blue-300 dark:peer-focus:ring-blue-800 rounded-full peer dark:bg-gray-700 peer-checked:after:translate-x-full rtl:peer-checked:after:-translate-x-full peer-checked:after:border-white after:content-[""] after:absolute after:top-[2px] after:start-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all dark:border-gray-600 peer-checked:bg-blue-600' />
          </label>
        </div>
      </Card>

      {autoSave && (
        <Card className='p-4'>
          <div className='flex items-center gap-2 mb-3'>
            <Clock className='w-5 h-5 text-gray-600 dark:text-gray-400' />
            <h4 className='text-sm font-medium text-gray-900 dark:text-white'>
              自动保存间隔
            </h4>
          </div>
          <div className='grid grid-cols-2 gap-2'>
            {intervals.map((interval) => (
              <button
                key={interval.value}
                className={`px-4 py-2 rounded-lg text-sm transition-colors ${
                  autoSaveInterval === interval.value
                    ? 'bg-blue-50 dark:bg-blue-900/20 text-blue-600 dark:text-blue-400'
                    : 'text-gray-700 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-800'
                }`}
                onClick={() => onAutoSaveIntervalChange(interval.value)}
              >
                {interval.label}
              </button>
            ))}
          </div>
        </Card>
      )}

      <Card className='p-4'>
        <div className='flex items-center gap-2 mb-3'>
          <Globe className='w-5 h-5 text-gray-600 dark:text-gray-400' />
          <h4 className='text-sm font-medium text-gray-900 dark:text-white'>
            语言设置
          </h4>
        </div>
        <div className='grid grid-cols-3 gap-2'>
          {languages.map((lang) => (
            <button
              key={lang.value}
              className={`px-4 py-2 rounded-lg text-sm transition-colors ${
                language === lang.value
                  ? 'bg-blue-50 dark:bg-blue-900/20 text-blue-600 dark:text-blue-400'
                  : 'text-gray-700 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-800'
              }`}
              onClick={() => onLanguageChange(lang.value)}
            >
              {lang.label}
            </button>
          ))}
        </div>
      </Card>

      <Card className='p-4'>
        <h4 className='text-sm font-medium text-gray-900 dark:text-white mb-2'>
          编辑器设置
        </h4>
        <div className='space-y-3'>
          <div className='flex items-center justify-between'>
            <span className='text-sm text-gray-600 dark:text-gray-400'>
              显示行号
            </span>
            <label className='relative inline-flex items-center cursor-pointer'>
              <input
                type='checkbox'
                className='sr-only peer'
                defaultChecked={true}
              />
              <div className='w-11 h-6 bg-gray-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-blue-300 dark:peer-focus:ring-blue-800 rounded-full peer dark:bg-gray-700 peer-checked:after:translate-x-full rtl:peer-checked:after:-translate-x-full peer-checked:after:border-white after:content-[""] after:absolute after:top-[2px] after:start-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all dark:border-gray-600 peer-checked:bg-blue-600' />
            </label>
          </div>
          <div className='flex items-center justify-between'>
            <span className='text-sm text-gray-600 dark:text-gray-400'>
              自动换行
            </span>
            <label className='relative inline-flex items-center cursor-pointer'>
              <input
                type='checkbox'
                className='sr-only peer'
                defaultChecked={true}
              />
              <div className='w-11 h-6 bg-gray-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-blue-300 dark:peer-focus:ring-blue-800 rounded-full peer dark:bg-gray-700 peer-checked:after:translate-x-full rtl:peer-checked:after:-translate-x-full peer-checked:after:border-white after:content-[""] after:absolute after:top-[2px] after:start-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all dark:border-gray-600 peer-checked:bg-blue-600' />
            </label>
          </div>
          <div className='flex items-center justify-between'>
            <span className='text-sm text-gray-600 dark:text-gray-400'>
              拼写检查
            </span>
            <label className='relative inline-flex items-center cursor-pointer'>
              <input
                type='checkbox'
                className='sr-only peer'
                defaultChecked={false}
              />
              <div className='w-11 h-6 bg-gray-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-blue-300 dark:peer-focus:ring-blue-800 rounded-full peer dark:bg-gray-700 peer-checked:after:translate-x-full rtl:peer-checked:after:-translate-x-full peer-checked:after:border-white after:content-[""] after:absolute after:top-[2px] after:start-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all dark:border-gray-600 peer-checked:bg-blue-600' />
            </label>
          </div>
        </div>
      </Card>
    </div>
  );
};

export default Preferences;