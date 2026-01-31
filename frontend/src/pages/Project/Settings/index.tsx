import { useState } from 'react';
import { useParams } from 'react-router-dom';
import { Settings as SettingsIcon, Database } from 'lucide-react';
import { Card } from '@/components/common/Card';
import { DataManagement } from '@/components/features/settings/DataManagement';
import toast from '@/utils/toast';

/**
 * 项目设置页面
 */
export default function ProjectSettings() {
  const { projectId } = useParams<{ projectId: string }>();
  const [activeTab, setActiveTab] = useState<'data'>('data');

  const handleExport = async () => {
    try {
      // TODO: 实现数据导出
      toast.info('导出功能开发中...');
    } catch (error) {
      toast.error('导出失败');
    }
  };

  const handleBackup = async () => {
    try {
      // TODO: 实现数据备份
      toast.info('备份功能开发中...');
    } catch (error) {
      toast.error('备份失败');
    }
  };

  const handleCleanup = async () => {
    try {
      // TODO: 实现数据清理
      toast.info('清理功能开发中...');
    } catch (error) {
      toast.error('清理失败');
    }
  };

  const tabs = [
    {
      key: 'data',
      label: '数据管理',
      icon: <Database className='w-5 h-5' />,
    },
  ];

  return (
    <div className="h-full flex flex-col bg-gradient-to-br from-slate-50 via-blue-50 to-purple-50 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900 p-6">
      <div className="flex items-center gap-3 mb-6">
        <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg shadow-lg shadow-blue-500/25">
          <span className="text-2xl">⚙️</span>
        </div>
        <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-400 dark:to-purple-400 bg-clip-text text-transparent">
          项目设置
        </h1>
      </div>

      <div className="flex gap-6 flex-1 overflow-auto">
        {/* 左侧：标签页 */}
        <div className="w-64">
          <Card className="p-2 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-lg">
            {tabs.map((tab) => (
              <button
                key={tab.key}
                className={`w-full px-4 py-3 rounded-lg text-left transition-all duration-300 flex items-center gap-3 mb-2 ${
                  activeTab === tab.key
                    ? 'bg-gradient-to-r from-blue-500 to-purple-500 text-white shadow-md transform scale-[1.02]'
                    : 'text-gray-700 dark:text-gray-300 hover:bg-gradient-to-r hover:from-blue-50 hover:to-purple-50 dark:hover:from-blue-900/20 dark:hover:to-purple-900/20'
                }`}
                onClick={() => setActiveTab(tab.key as any)}
              >
                {tab.icon}
                <span className="font-medium">{tab.label}</span>
              </button>
            ))}
          </Card>
        </div>

        {/* 右侧：内容区域 */}
        <div className="flex-1">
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