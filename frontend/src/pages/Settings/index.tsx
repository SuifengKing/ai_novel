import { useState, useEffect } from 'react';
import { Settings as SettingsIcon, Cpu, Palette, Database } from 'lucide-react';
import { Card } from '@/components/common/Card';
import { AIConfig, type AIConfig as AIConfigType } from '@/components/features/settings/AIConfig';
import { Preferences } from '@/components/features/settings/Preferences';
import { Theme } from '@/components/features/settings/Theme';
import { DataManagement } from '@/components/features/settings/DataManagement';
import { useUIStore } from '@/stores/uiStore';

/**
 * 设置页面
 */
export default function Settings() {
  const { setTheme } = useUIStore();
  const [activeTab, setActiveTab] = useState<'ai' | 'preferences' | 'theme' | 'data'>('ai');
  
  const [aiConfigs, setAIConfigs] = useState<AIConfigType[]>([
    {
      id: 1,
      provider_name: 'OpenAI',
      api_url: 'https://api.openai.com/v1',
      api_key: 'sk-xxxxxxxxxxxxxxxxxxxxxxxx',
      is_enabled: true,
    },
  ]);
  
  const [preferences, setPreferences] = useState({
    autoSave: true,
    autoSaveInterval: 30,
    language: 'zh-CN',
  });

  const handleAIConfigAdd = (config: Omit<AIConfigType, 'id'>) => {
    const newConfig = {
      ...config,
      id: Date.now(),
    };
    setAIConfigs([...aiConfigs, newConfig]);
  };

  const handleAIConfigUpdate = (id: number, config: Partial<AIConfigType>) => {
    setAIConfigs(aiConfigs.map((c) => (c.id === id ? { ...c, ...config } : c)));
  };

  const handleAIConfigDelete = (id: number) => {
    setAIConfigs(aiConfigs.filter((c) => c.id !== id));
  };

  const handleExport = async () => {
    // TODO: 实现数据导出
    console.log('导出数据');
  };

  const handleBackup = async () => {
    // TODO: 实现数据备份
    console.log('备份数据');
  };

  const handleCleanup = async () => {
    // TODO: 实现数据清理
    console.log('清理数据');
  };

  const tabs = [
    {
      key: 'ai',
      label: 'AI配置',
      icon: <Cpu className='w-5 h-5' />,
    },
    {
      key: 'preferences',
      label: '个人偏好',
      icon: <SettingsIcon className='w-5 h-5' />,
    },
    {
      key: 'theme',
      label: '主题',
      icon: <Palette className='w-5 h-5' />,
    },
    {
      key: 'data',
      label: '数据管理',
      icon: <Database className='w-5 h-5' />,
    },
  ];

  return (
    <div className='h-full flex flex-col p-6'>
      <h1 className='text-2xl font-bold text-gray-900 dark:text-white mb-6'>
        设置
      </h1>

      <div className='flex gap-6 flex-1 overflow-auto'>
        {/* 左侧：标签页 */}
        <div className='w-64'>
          <Card className='p-2'>
            {tabs.map((tab) => (
              <button
                key={tab.key}
                className={w-full px-4 py-3 rounded-lg text-left transition-colors flex items-center gap-3 mb-2 }
                onClick={() => setActiveTab(tab.key as any)}
              >
                {tab.icon}
                <span>{tab.label}</span>
              </button>
            ))}
          </Card>
        </div>

        {/* 右侧：内容区域 */}
        <div className='flex-1'>
          {activeTab === 'ai' && (
            <AIConfig
              configs={aiConfigs}
              onConfigAdd={handleAIConfigAdd}
              onConfigUpdate={handleAIConfigUpdate}
              onConfigDelete={handleAIConfigDelete}
            />
          )}

          {activeTab === 'preferences' && (
            <Preferences
              autoSave={preferences.autoSave}
              autoSaveInterval={preferences.autoSaveInterval}
              language={preferences.language}
              onAutoSaveChange={(value) =>
                setPreferences({ ...preferences, autoSave: value })
              }
              onAutoSaveIntervalChange={(value) =>
                setPreferences({ ...preferences, autoSaveInterval: value })
              }
              onLanguageChange={(value) =>
                setPreferences({ ...preferences, language: value })
              }
            />
          )}

          {activeTab === 'theme' && (
            <Theme
              theme={'light'}
              onThemeChange={(theme) => {
                setTheme(theme as 'light' | 'dark' | 'auto');
              }}
            />
          )}

          {activeTab === 'data' && (
            <DataManagement
              onExport={handleExport}
              onBackup={handleBackup}
              onCleanup={handleCleanup}
            />
          )}
        </div>
      </div>
    </div>
  );
}
