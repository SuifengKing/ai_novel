import React from 'react';
import { Button } from '@/components/common/Button';
import { Card } from '@/components/common/Card';

interface PolishSelectorProps {
  mode: 'selection' | 'full';
  onModeChange: (mode: 'selection' | 'full') => void;
  selectedText: string;
  fullText: string;
}

export const PolishSelector: React.FC<PolishSelectorProps> = ({
  mode,
  onModeChange,
  selectedText,
  fullText,
}) => {
  return (
    <Card className='p-4'>
      <h3 className='text-lg font-semibold text-gray-900 dark:text-white mb-4'>
        ��ɫ��Χ
      </h3>
      
      <div className='space-y-3'>
        <button
          className='w-full px-4 py-3 rounded-lg text-left transition-colors'
          onClick={() => onModeChange('selection')}
          disabled={!selectedText}
        >
          <div className='flex items-center justify-between'>
            <div>
              <div className='font-medium'>选中内容</div>
              <div className='text-sm opacity-80 mt-1'>
                {selectedText ? `${selectedText.substring(0, 50)}...` : '请在编辑器中选中需要润色的文本'}
              </div>
            </div>
            {selectedText && (
              <span className='text-xs bg-white bg-opacity-20 px-2 py-1 rounded'>
                {selectedText.length}字
              </span>
            )}
          </div>
        </button>

        <button
          className='w-full px-4 py-3 rounded-lg text-left transition-colors'
          onClick={() => onModeChange('full')}
        >
          <div className='flex items-center justify-between'>
            <div>
              <div className='font-medium'>全文润色</div>
              <div className='text-sm opacity-80 mt-1'>
                {fullText ? `${fullText.substring(0, 50)}...` : '全文内容'}
              </div>
            </div>
            {fullText && (
              <span className='text-xs bg-white bg-opacity-20 px-2 py-1 rounded'>
                {fullText.length}字
              </span>
            )}
          </div>
        </button>
      </div>

      {mode === 'selection' && !selectedText && (
        <div className='mt-4 p-3 bg-yellow-50 dark:bg-yellow-900 border border-yellow-200 dark:border-yellow-700 rounded-lg'>
          <p className='text-sm text-yellow-800 dark:text-yellow-200'>
            ?? ��ʾ�������ڱ༭����ѡ��Ҫ��ɫ���ı�
          </p>
        </div>
      )}
    </Card>
  );
};

export default PolishSelector;
