import React from 'react';
import { Card } from '@/components/common/Card';

interface StyleSelectorProps {
  style: string;
  onStyleChange: (style: string) => void;
}

const styles = [
  { value: 'formal', label: '正式', icon: '👔', description: '专业、严谨的表达方式' },
  { value: 'casual', label: '轻松', icon: '😊', description: '轻松、自然的表达方式' },
  { value: 'literary', label: '文艺', icon: '📚', description: '优美、富有诗意的表达方式' },
  { value: 'concise', label: '简洁', icon: '✂️', description: '简洁明了的表达方式' },
  { value: 'detailed', label: '详细', icon: '📝', description: '丰富详细的表达方式' },
];

export const StyleSelector: React.FC<StyleSelectorProps> = ({ style: _style, onStyleChange }) => {
  return (
    <Card className='p-4'>
      <h3 className='text-lg font-semibold text-gray-900 dark:text-white mb-4'>
        润色风格
      </h3>
      
      <div className='grid grid-cols-1 gap-2'>
        {styles.map((s) => (
          <button
            key={s.value}
            className='w-full px-4 py-3 rounded-lg text-left transition-colors hover:bg-gray-100 dark:hover:bg-gray-800'
            onClick={() => onStyleChange(s.value)}
          >
            <div className='flex items-center gap-3'>
              <span className='text-2xl'>{s.icon}</span>
              <div className='flex-1'>
                <div className='font-medium text-gray-900 dark:text-white'>{s.label}</div>
                <div className='text-sm text-gray-500 dark:text-gray-400 mt-1'>
                  {s.description}
                </div>
              </div>
            </div>
          </button>
        ))}
      </div>
    </Card>
  );
};

export default StyleSelector;