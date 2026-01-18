import React from 'react';
import { Card } from '@/components/common/Card';
import type { GenerateParams } from '@/types';

interface ConfigPanelProps {
  contentType: string;
  params: GenerateParams;
  onContentTypeChange: (type: string) => void;
  onParamsChange: (params: GenerateParams) => void;
}

export const ConfigPanel: React.FC<ConfigPanelProps> = ({
  contentType,
  params,
  onContentTypeChange,
  onParamsChange,
}) => {
  const contentTypes = [
    { value: 'worldview', label: '世界观', icon: '🌍' },
    { value: 'character', label: '角色', icon: '👤' },
    { value: 'scene', label: '场景', icon: '🏞️' },
    { value: 'outline', label: '大纲', icon: '📝' },
    { value: 'detailed-outline', label: '细纲', icon: '📄' },
    { value: 'chapter', label: '章节', icon: '📖' },
  ];

  const styles = ['简洁', '详细', '生动', '正式', '活泼'];

  return (
    <Card className="p-4">
      <h2 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">
        生成内容类型
      </h2>
      <div className="space-y-2">
        {contentTypes.map((type) => (
          <button
            key={type.value}
            className={`w-full px-4 py-3 rounded-lg text-left transition-colors flex items-center gap-3 ${
              contentType === type.value
                ? 'bg-blue-50 dark:bg-blue-900/20 text-blue-600 dark:text-blue-400 border-2 border-blue-500'
                : 'bg-gray-50 dark:bg-gray-800 text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-700 border-2 border-transparent'
            }`}
            onClick={() => onContentTypeChange(type.value)}
          >
            <span className="text-xl">{type.icon}</span>
            <span>{type.label}</span>
          </button>
        ))}
      </div>

      <h2 className="text-lg font-semibold text-gray-900 dark:text-white mt-6 mb-4">
        生成参数
      </h2>
      <div className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            生成字数
          </label>
          <input
            type="number"
            min="100"
            max="5000"
            step="100"
            className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white"
            value={params.length || 500}
            onChange={(e) =>
              onParamsChange({ ...params, length: Number(e.target.value) })
            }
          />
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            风格
          </label>
          <select
            className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white"
            value={params.style || '详细'}
            onChange={(e) =>
              onParamsChange({ ...params, style: e.target.value })
            }
          >
            {styles.map((s) => (
              <option key={s} value={s}>
                {s}
              </option>
            ))}
          </select>
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            创造性参数: {params.temperature || 0.7}
          </label>
          <input
            type="range"
            min="0"
            max="1"
            step="0.1"
            className="w-full"
            value={params.temperature || 0.7}
            onChange={(e) =>
              onParamsChange({ ...params, temperature: Number(e.target.value) })
            }
          />
          <div className="flex justify-between text-xs text-gray-500 dark:text-gray-400 mt-1">
            <span>保守</span>
            <span>创新</span>
          </div>
        </div>
      </div>
    </Card>
  );
};

export default ConfigPanel;
