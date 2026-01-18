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
    <div className='h-full flex flex-col p-6'>
      <h1 className='text-2xl font-bold text-gray-900 dark:text-white mb-6'>
        项目设置
      </h1>

      <div className='flex gap-6 flex-1 overflow-auto'>
        {/* 左侧：标签页 */}
        <div className='w-64'>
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
        <div className='flex-1'>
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