import React from 'react';
import { Download, Upload, Trash2 } from 'lucide-react';
import { Button } from '@/components/common/Button';
import { Card } from '@/components/common/Card';
import toast from '@/utils/toast';

export interface DataManagementProps {
  onExport: () => Promise<void>;
  onBackup: () => Promise<void>;
  onCleanup: () => Promise<void>;
}

export const DataManagement: React.FC<DataManagementProps> = ({
  onExport,
  onBackup,
  onCleanup,
}) => {
  const handleExport = async () => {
    try {
      await onExport();
      toast.success('数据导出成功');
    } catch {
      toast.error('数据导出失败');
    }
  };

  const handleBackup = async () => {
    try {
      await onBackup();
      toast.success('数据备份成功');
    } catch {
      toast.error('数据备份失败');
    }
  };

  const handleCleanup = async () => {
    try {
      await onCleanup();
      toast.success('数据清理成功');
    } catch {
      toast.error('数据清理失败');
    }
  };

  return (
    <div className='space-y-4'>
      <h3 className='text-lg font-semibold text-gray-900 dark:text-white'>
        数据管理
      </h3>

      <Card className='p-4'>
        <h4 className='text-sm font-medium text-gray-900 dark:text-white mb-4'>
          导出数据
        </h4>
        <p className='text-sm text-gray-600 dark:text-gray-400 mb-4'>
          将项目数据导出为JSON文件,便于备份和迁移
        </p>
        <Button
          variant='primary'
          icon={<Download className='w-4 h-4' />}
          onClick={handleExport}
        >
          导出数据
        </Button>
      </Card>

      <Card className='p-4'>
        <h4 className='text-sm font-medium text-gray-900 dark:text-white mb-4'>
          备份数据
        </h4>
        <p className='text-sm text-gray-600 dark:text-gray-400 mb-4'>
          创建当前数据的完整备份快照
        </p>
        <Button
          variant='secondary'
          icon={<Upload className='w-4 h-4' />}
          onClick={handleBackup}
        >
          创建备份
        </Button>
      </Card>

      <Card className='p-4 border-red-200 dark:border-red-800'>
        <h4 className='text-sm font-medium text-red-900 dark:text-red-200 mb-4'>
          清理数据
        </h4>
        <p className='text-sm text-gray-600 dark:text-gray-400 mb-4'>
          清除缓存和临时文件,释放存储空间
        </p>
        <div className='flex items-center gap-2'>
          <Button
            variant='danger'
            icon={<Trash2 className='w-4 h-4' />}
            onClick={handleCleanup}
          >
            清理数据
          </Button>
        </div>
        <div className='mt-4 p-3 bg-red-50 dark:bg-red-900 border border-red-200 dark:border-red-700 rounded-lg'>
          <p className='text-sm text-red-800 dark:text-red-200'>
            ?? 警告：清理操作将删除缓存和临时文件,此操作不可撤销。
          </p>
        </div>
      </Card>

      <Card className='p-4'>
        <h4 className='text-sm font-medium text-gray-900 dark:text-white mb-2'>
          存储使用情况
        </h4>
        <div className='space-y-2'>
          <div className='flex items-center justify-between text-sm'>
            <span className='text-gray-600 dark:text-gray-400'>本地存储</span>
            <span className='text-gray-900 dark:text-white'>2.5 MB</span>
          </div>
          <div className='flex items-center justify-between text-sm'>
            <span className='text-gray-600 dark:text-gray-400'>缓存数据</span>
            <span className='text-gray-900 dark:text-white'>1.2 MB</span>
          </div>
          <div className='flex items-center justify-between text-sm'>
            <span className='text-gray-600 dark:text-gray-400'>总计</span>
            <span className='text-gray-900 dark:text-white font-semibold'>3.7 MB</span>
          </div>
        </div>
      </Card>
    </div>
  );
};

export default DataManagement;
