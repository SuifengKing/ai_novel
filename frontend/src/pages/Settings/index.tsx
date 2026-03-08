import { useState, useEffect } from 'react';
import { Settings as SettingsIcon, Cpu, Palette, Database, FolderOpen, Book, Lightbulb } from 'lucide-react';
import { Header } from '@/components/layout/Header';
import { Sidebar } from '@/components/layout/Sidebar';
import { Footer } from '@/components/layout/Footer';
import { Card } from '@/components/common/Card';
import { AIConfig, type AIConfig as AIConfigType } from '@/components/features/settings/AIConfig';
import { Preferences } from '@/components/features/settings/Preferences';
import { Theme } from '@/components/features/settings/Theme';
import { DataManagement } from '@/components/features/settings/DataManagement';
import { useUIStore } from '@/stores/uiStore';
import { useAIAPIConfigStore } from '@/stores/aiAPIConfigStore';
import { ROUTES } from '@/constants/routes';
import type { MenuItem } from '@/types';
import toast from '@/utils/toast';

/**
 * 设置页面
 */
export default function Settings() {
  const { setTheme } = useUIStore();
  const [activeTab, setActiveTab] = useState<'ai' | 'preferences' | 'theme' | 'data'>('ai');
  
  const { apiConfigs, loading, fetchAPIConfigs, createAPIConfig, updateAPIConfig, deleteAPIConfig } = useAIAPIConfigStore();
  
  const [preferences, setPreferences] = useState({
    autoSave: true,
    autoSaveInterval: 30,
    language: 'zh-CN',
  });

  // 全局菜单项
  const globalMenuItems: MenuItem[] = [
    { id: 'home', label: '首页', icon: <span className="text-xl">🏠</span>, path: ROUTES.HOME },
    { id: 'inspiration', label: '灵感生成器', icon: <span className="text-xl">💡</span>, path: ROUTES.INSPIRATION },
    { id: 'ai-chat', label: 'AI对话', icon: <span className="text-xl">💬</span>, path: ROUTES.AI_CHAT },
    { id: 'role-templates', label: '角色模板', icon: <span className="text-xl">🎭</span>, path: ROUTES.ROLE_TEMPLATES },
    { id: 'settings', label: '设置', icon: <span className="text-xl">⚙️</span>, path: ROUTES.SETTINGS },
  ];

  // 加载AI配置
  useEffect(() => {
    fetchAPIConfigs();
  }, [fetchAPIConfigs]);

  const handleAIConfigAdd = async (config: Omit<AIConfigType, 'id'>) => {
    try {
      await createAPIConfig(config);
      toast.success('添加成功');
    } catch (error) {
      toast.error('添加失败');
    }
  };

  const handleAIConfigUpdate = async (id: number, config: Partial<AIConfigType>) => {
    try {
      await updateAPIConfig(id, config);
      toast.success('更新成功');
    } catch (error) {
      toast.error('更新失败');
    }
  };

  const handleAIConfigDelete = async (id: number) => {
    try {
      await deleteAPIConfig(id);
      toast.success('删除成功');
    } catch (error) {
      toast.error('删除失败');
    }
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
      label: '用户偏好',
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
    <div className="min-h-screen bg-gray-50">
      <Header />

      <div className="flex pt-16 pb-12">
        <Sidebar
          menuItems={globalMenuItems}
          activeMenu="settings"
          onMenuClick={(menuId) => {
            if (menuId === 'home') {
              window.location.href = ROUTES.HOME;
            } else if (menuId === 'inspiration') {
              window.location.href = ROUTES.INSPIRATION;
            } else if (menuId === 'ai-chat') {
              window.location.href = ROUTES.AI_CHAT;
            } else if (menuId === 'role-templates') {
              window.location.href = ROUTES.ROLE_TEMPLATES;
            }
          }}
        />

        <main className="flex-1 ml-64 p-8">
          <h1 className='text-2xl font-bold text-gray-900 dark:text-white mb-6'>
            设置
          </h1>

          <div className='flex gap-6'>
            {/* 左侧：标签页 */}
            <div className='w-64 flex-shrink-0'>
              <Card className='p-2'>
                {tabs.map((tab) => (
                  <button
                    key={tab.key}
                    className={`w-full px-4 py-3 rounded-lg text-left transition-colors flex items-center gap-3 mb-2 ${
                      activeTab === tab.key
                        ? 'bg-blue-50 dark:bg-blue-900/20 text-blue-600 dark:text-blue-400'
                        : 'text-gray-700 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-800'
                    }`}
                    onClick={() => setActiveTab(tab.key as any)}
                  >
                    {tab.icon}
                    <span>{tab.label}</span>
                  </button>
                ))}
              </Card>
            </div>

            {/* 右侧：内容区域 */}
            <div className='flex-1 min-w-0'>
              {activeTab === 'ai' && (
                <AIConfig
                  configs={apiConfigs}
                  loading={loading}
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
                    if (theme !== 'auto') {
                      setTheme(theme);
                    }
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
        </main>
      </div>

      <Footer />
    </div>
  );
}