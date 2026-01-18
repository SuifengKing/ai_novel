import React from 'react';
import { Card } from '@/components/common/Card';

interface StyleSelectorProps {
  style: string;
  onStyleChange: (style: string) => void;
}

const styles = [
  { value: 'formal', label: '��ʽ', icon: '??', description: 'רҵ���Ͻ��ı��﷽ʽ' },
  { value: 'casual', label: '����', icon: '??', description: '���ɡ���Ȼ�ı��﷽ʽ' },
  { value: 'literary', label: '����', icon: '??', description: '����������ʫ��ı��﷽ʽ' },
  { value: 'concise', label: '���', icon: '??', description: '������ֱ�ӵı��﷽ʽ' },
  { value: 'detailed', label: '��ϸ', icon: '??', description: '�ḻ��ϸ�µı��﷽ʽ' },
];

export const StyleSelector: React.FC<StyleSelectorProps> = ({ style, onStyleChange }) => {
  return (
    <Card className='p-4'>
      <h3 className='text-lg font-semibold text-gray-900 dark:text-white mb-4'>
        ��ɫ���
      </h3>
      
      <div className='grid grid-cols-1 gap-2'>
        {styles.map((s) => (
          <button
            key={s.value}
            className='w-full px-4 py-3 rounded-lg text-left transition-colors'
            onClick={() => onStyleChange(s.value)}
          >
            <div className='flex items-center gap-3'>
              <span className='text-2xl'>{s.icon}</span>
              <div className='flex-1'>
                <div className='font-medium'>{s.label}</div>
                <div className='text-sm mt-1'>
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
