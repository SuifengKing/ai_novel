import React, { useState } from 'react';
import { Button } from '@/components/common/Button';
import { Card } from '@/components/common/Card';
import { DiffViewer } from '@/components/features/ai/AIPolish/DiffViewer';
import type { GenerateParams } from '@/types';

interface ComparisonViewProps {
  original: string;
  modified: string;
  onApply: (content: string) => void;
  onCancel: () => void;
  onRegenerate: () => void;
  isRegenerating?: boolean;
}

export const ComparisonView: React.FC<ComparisonViewProps> = ({
  original,
  modified,
  onApply,
  onCancel,
  onRegenerate,
  isRegenerating = false,
}) => {
  const [splitView, setSplitView] = useState(true);
  const [showStats, setShowStats] = useState(true);

  const calculateStats = () => {
    const originalWords = original.trim().split(/\s+/).filter(w => w.length > 0).length;
    const modifiedWords = modified.trim().split(/\s+/).filter(w => w.length > 0).length;
    const wordDiff = modifiedWords - originalWords;
    const percentChange = originalWords > 0 ? ((wordDiff / originalWords) * 100).toFixed(1) : 0;
    
    return {
      originalWords,
      modifiedWords,
      wordDiff,
      percentChange,
    };
  };

  const stats = calculateStats();

  return (
    <div className='flex flex-col h-full'>
      {/* ������ */}
      <div className='flex items-center justify-between mb-4'>
        <div className='flex items-center gap-2'>
          <h3 className='text-lg font-semibold text-gray-900 dark:text-white'>
            �Ա���ͼ
          </h3>
          {showStats && (
            <div className='flex items-center gap-4 text-sm'>
              <span className='text-gray-600 dark:text-gray-400'>
                ԭ��: {stats.originalWords}��
              </span>
              <span className='text-gray-600 dark:text-gray-400'>
                ��ɫ��: {stats.modifiedWords}��
              </span>
              <span className={stats.wordDiff > 0 ? 'text-green-600' : 'text-red-600'}>
                {stats.wordDiff > 0 ? '+' : ''}{stats.wordDiff}�� ({stats.percentChange}%)
              </span>
            </div>
          )}
        </div>
        <div className='flex items-center gap-2'>
          <Button
            variant='ghost'
            size='sm'
            onClick={() => setShowStats(!showStats)}
          >
            {showStats ? '����' : '��ʾ'}ͳ��
          </Button>
          <Button
            variant='ghost'
            size='sm'
            onClick={() => setSplitView(!splitView)}
          >
            {splitView ? '����' : 'ͳһ'}
          </Button>
        </div>
      </div>

      {/* ����鿴�� */}
      <Card className='flex-1 overflow-auto'>
        <DiffViewer original={original} modified={modified} splitView={splitView} />
      </Card>

      {/* ������ť */}
      <div className='flex items-center justify-between mt-4'>
        <div className='flex items-center gap-2'>
          <Button
            variant='secondary'
            onClick={onCancel}
          >
            ȡ��
          </Button>
          <Button
            variant='ghost'
            onClick={onRegenerate}
            disabled={isRegenerating}
          >
            {isRegenerating ? '����������...' : '��������'}
          </Button>
        </div>
        <Button
          variant='primary'
          onClick={() => onApply(modified)}
        >
          Ӧ����ɫ
        </Button>
      </div>

      {/* ��ʾ��Ϣ */}
      <div className='mt-4 p-3 bg-blue-50 dark:bg-blue-900 border border-blue-200 dark:border-blue-700 rounded-lg'>
        <p className='text-sm text-blue-800 dark:text-blue-200'>
          ?? ��ʾ����ɫ��ʾ�������ݣ���ɫ��ʾɾ�����ݡ����"Ӧ����ɫ"��ʹ����ɫ��������滻ԭ�ġ�
        </p>
      </div>
    </div>
  );
};

export default ComparisonView;
