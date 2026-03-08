import React, { useState } from 'react';
import { Plus, Trash2, Edit2, Check, X, Key } from 'lucide-react';
import { Button } from '@/components/common/Button';
import { Card } from '@/components/common/Card';
import { Input } from '@/components/common/Input';
import toast from '@/utils/toast';

export interface AIConfig {
  id: number;
  provider_name: string;
  api_url: string;
  api_key?: string;
  is_enabled: boolean;
}

interface AIConfigProps {
  configs: AIConfig[];
  loading?: boolean;
  onConfigAdd: (config: Omit<AIConfig, 'id'>) => void;
  onConfigUpdate: (id: number, config: Partial<AIConfig>) => void;
  onConfigDelete: (id: number) => void;
}

export const AIConfig: React.FC<AIConfigProps> = ({
  configs,
  loading = false,
  onConfigAdd,
  onConfigUpdate,
  onConfigDelete,
}) => {
  const [isAdding, setIsAdding] = useState(false);
  const [editingId, setEditingId] = useState<number | null>(null);
  const [formData, setFormData] = useState({
    provider_name: '',
    api_url: '',
    api_key: '',
  });

  const handleAdd = () => {
    if (!formData.provider_name || !formData.api_url || !formData.api_key) {
      toast.error('请填写所有必填项');
      return;
    }

    onConfigAdd({
      ...formData,
      is_enabled: true,
    });

    setFormData({ provider_name: '', api_url: '', api_key: '' });
    setIsAdding(false);
  };

  const handleUpdate = () => {
    if (editingId === null) return;

    onConfigUpdate(editingId, {
      ...formData,
    });

    setEditingId(null);
    setFormData({ provider_name: '', api_url: '', api_key: '' });
  };

  const handleEdit = (config: AIConfig) => {
    setEditingId(config.id);
    setFormData({
      provider_name: config.provider_name,
      api_url: config.api_url,
      api_key: config.api_key || '',
    });
  };

  const handleCancel = () => {
    setIsAdding(false);
    setEditingId(null);
    setFormData({ provider_name: '', api_url: '', api_key: '' });
  };

  const handleToggle = (config: AIConfig) => {
    onConfigUpdate(config.id, { is_enabled: !config.is_enabled });
  };

  return (
    <div className='space-y-4'>
      <div className='flex items-center justify-between'>
        <h3 className='text-lg font-semibold text-gray-900 dark:text-white'>
          AI配置
        </h3>
        <Button
          variant='primary'
          size='sm'
          icon={<Plus className='w-4 h-4' />}
          onClick={() => setIsAdding(true)}
          disabled={loading || isAdding || editingId !== null}
        >
          添加配置
        </Button>
      </div>

      {loading && (
        <Card className='p-8 text-center'>
          <div className='text-gray-400'>加载中...</div>
        </Card>
      )}

      {/* 添加/编辑表单 */}
      {(isAdding || editingId !== null) && (
        <Card className='p-4'>
          <div className='space-y-4'>
            <div>
              <label className='block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2'>
                服务商名称 <span className='text-red-500'>*</span>
              </label>
              <Input
                type='text'
                placeholder='例如: OpenAI、Claude'
                value={formData.provider_name}
                onChange={(e) =>
                  setFormData({ ...formData, provider_name: e.target.value })
                }
              />
            </div>

            <div>
              <label className='block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2'>
                API URL <span className='text-red-500'>*</span>
              </label>
              <Input
                type='text'
                placeholder='https://api.openai.com/v1'
                value={formData.api_url}
                onChange={(e) =>
                  setFormData({ ...formData, api_url: e.target.value })
                }
              />
            </div>

            <div>
              <label className='block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2'>
                API Key <span className='text-red-500'>*</span>
              </label>
              <div className='relative'>
                <Input
                  type={editingId !== null ? 'text' : 'password'}
                  placeholder='sk-...'
                  value={formData.api_key}
                  onChange={(e) =>
                    setFormData({ ...formData, api_key: e.target.value })
                  }
                />
                <Key className='absolute right-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400' />
              </div>
            </div>

            <div className='flex gap-2'>
              <Button onClick={editingId !== null ? handleUpdate : handleAdd}>
                {editingId !== null ? '保存' : '添加'}
              </Button>
              <Button variant='text' onClick={handleCancel}>
                取消
              </Button>
            </div>
          </div>
        </Card>
      )}

      {/* 配置列表 */}
      {!loading && (
        <div className='space-y-2'>
          {configs.map((config) => (
            <Card key={config.id} className='p-4'>
            <div className='flex items-start justify-between'>
              <div className='flex-1'>
                <div className='flex items-center gap-2 mb-2'>
                  <span className='font-semibold text-gray-900 dark:text-white'>
                    {config.provider_name}
                  </span>
                  <span
                    className={`px-2 py-1 text-xs rounded ${
                      config.is_enabled
                        ? 'bg-green-100 text-green-800 dark:bg-green-900 dark:text-green-200'
                        : 'bg-gray-100 text-gray-800 dark:bg-gray-700 dark:text-gray-300'
                    }`}
                  >
                    {config.is_enabled ? '已启用' : '已禁用'}
                  </span>
                </div>
                <div className='text-sm text-gray-600 dark:text-gray-400 space-y-1'>
                  <div>URL: {config.api_url}</div>
                  <div>Key: {config.api_key?.substring(0, 8) || '未设置'}...</div>
                </div>
              </div>

              <div className='flex items-center gap-2'>
                <Button
                  variant='ghost'
                  size='sm'
                  icon={<Edit2 className='w-4 h-4' />}
                  onClick={() => handleEdit(config)}
                  disabled={isAdding || editingId !== null}
                >
                  编辑
                </Button>
                <Button
                  variant='ghost'
                  size='sm'
                  icon={<Trash2 className='w-4 h-4' />}
                  onClick={() => onConfigDelete(config.id)}
                  disabled={isAdding || editingId !== null}
                >
                  删除
                </Button>
                <Button
                  variant='ghost'
                  size='sm'
                  icon={config.is_enabled ? <Check className='w-4 h-4' /> : <X className='w-4 h-4' />}
                  onClick={() => handleToggle(config)}
                  disabled={isAdding || editingId !== null}
                >
                  {config.is_enabled ? '禁用' : '启用'}
                </Button>
              </div>
            </div>
          </Card>
        ))}
      </div>
      )}

      {configs.length === 0 && !isAdding && !loading && (
        <Card className='p-8 text-center'>
          <div className='text-gray-400 text-4xl mb-4'>🔧</div>
          <p className='text-gray-600 dark:text-gray-400'>
            暂无AI配置，点击上方按钮添加
          </p>
        </Card>
      )}
    </div>
  );
};

export default AIConfig;