import React from 'react';
import { RotateCcw } from 'lucide-react';
import { Button } from '@/components/common/Button';
import { Card } from '@/components/common/Card';

interface RestoreButtonProps {
  onRestore: () => void;
  isRestoring?: boolean;
  disabled?: boolean;
}

export const RestoreButton: React.FC<RestoreButtonProps> = ({
  onRestore,
  isRestoring = false,
  disabled = false,
}) => {
  return (
    <Card className='p-4'>
      <div className='flex items-center gap-4'>
        <div className='flex-1'>
          <h3 className='text-lg font-semibold text-gray-900 dark:text-white mb-1'>
            恢复到这个版本
          </h3>
          <p className='text-sm text-gray-600 dark:text-gray-400'>
            将当前内容替换为选中版本的内容
          </p>
        </div>
        <Button
          variant='primary'
          icon={<RotateCcw className='w-5 h-5' />}
          onClick={onRestore}
          disabled={disabled || isRestoring}
        >
          {isRestoring ? '恢复中...' : '恢复'}
        </Button>
      </div>
      
      <div className='mt-4 p-3 bg-yellow-50 dark:bg-yellow-900 border border-yellow-200 dark:border-yellow-700 rounded-lg'>
        <p className='text-sm text-yellow-800 dark:text-yellow-200'>
          ?? 警告：恢复操作将覆盖当前内容，此操作不可撤销。建议在恢复前先备份当前内容。
        </p>
      </div>
    </Card>
  );
};

export default RestoreButton;
