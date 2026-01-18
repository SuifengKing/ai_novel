import React, { useState } from 'react';
import { useProjectStore } from '@/stores/projectStore';
import { Button } from '@/components/common/Button';
import { Input } from '@/components/common/Input';
import { Card } from '@/components/common/Card';
import { useUIStore } from '@/stores/uiStore';

/**
 * 基础信息页组件
 */
export const BasicInfo: React.FC = () => {
  const { currentProject, updateProject } = useProjectStore();
  const { addToast } = useUIStore();

  const [formData, setFormData] = useState({
    name: currentProject?.name || '',
    theme: currentProject?.theme || '',
    genre: currentProject?.genre || '',
    description: currentProject?.description || '',
  });

  const [loading, setLoading] = useState(false);

  // 处理表单提交
  const handleSubmit = async () => {
    if (!currentProject) return;

    setLoading(true);
    try {
      await updateProject(currentProject.id, formData);
      addToast({
        type: 'success',
        message: '保存成功',
      });
    } catch (error) {
      console.error('保存失败:', error);
      addToast({
        type: 'error',
        message: '保存失败，请重试',
      });
    } finally {
      setLoading(false);
    }
  };

  // 处理表单重置
  const handleReset = () => {
    if (currentProject) {
      setFormData({
        name: currentProject.name,
        theme: currentProject.theme,
        genre: currentProject.genre,
        description: currentProject.description,
      });
    }
  };

  if (!currentProject) {
    return <div className="text-gray-500">加载中...</div>;
  }

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold text-gray-900 mb-2">基础信息</h2>
        <p className="text-gray-600">编辑项目的基本信息</p>
      </div>

      <Card>
        <div className="p-6">
          <div className="space-y-6">
            {/* 项目名称 */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                项目名称 <span className="text-red-500">*</span>
              </label>
              <Input
                type="text"
                placeholder="输入项目名称"
                value={formData.name}
                onChange={(e) => setFormData({ ...formData, name: e.target.value })}
              />
            </div>

            {/* 主题设定 */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                主题设定
              </label>
              <Input
                type="text"
                placeholder="输入主题设定"
                value={formData.theme}
                onChange={(e) => setFormData({ ...formData, theme: e.target.value })}
              />
            </div>

            {/* 小说类型 */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                小说类型
              </label>
              <select
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-600 focus:border-transparent"
                value={formData.genre}
                onChange={(e) => setFormData({ ...formData, genre: e.target.value })}
              >
                <option value="">请选择类型</option>
                <option value="玄幻">玄幻</option>
                <option value="都市">都市</option>
                <option value="科幻">科幻</option>
                <option value="武侠">武侠</option>
                <option value="仙侠">仙侠</option>
                <option value="历史">历史</option>
                <option value="军事">军事</option>
                <option value="游戏">游戏</option>
                <option value="灵异">灵异</option>
                <option value="其他">其他</option>
              </select>
            </div>

            {/* 项目描述 */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                项目描述
              </label>
              <textarea
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-600 focus:border-transparent resize-none"
                rows={6}
                placeholder="输入项目描述"
                value={formData.description}
                onChange={(e) => setFormData({ ...formData, description: e.target.value })}
              />
            </div>
          </div>

          {/* 操作按钮 */}
          <div className="flex justify-end gap-3 mt-6 pt-6 border-t border-gray-200">
            <Button variant="text" onClick={handleReset} disabled={loading}>
              重置
            </Button>
            <Button variant="primary" onClick={handleSubmit} disabled={loading}>
              {loading ? '保存中...' : '保存'}
            </Button>
          </div>
        </div>
      </Card>

      {/* 项目统计信息 */}
      <Card>
        <div className="p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">项目统计</h3>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="p-4 bg-gray-50 rounded-lg">
              <div className="text-sm text-gray-600 mb-1">创建时间</div>
              <div className="text-lg font-semibold text-gray-900">
                {new Date(currentProject.created_at).toLocaleDateString('zh-CN')}
              </div>
            </div>
            <div className="p-4 bg-gray-50 rounded-lg">
              <div className="text-sm text-gray-600 mb-1">最后更新</div>
              <div className="text-lg font-semibold text-gray-900">
                {new Date(currentProject.updated_at).toLocaleDateString('zh-CN')}
              </div>
            </div>
            <div className="p-4 bg-gray-50 rounded-lg">
              <div className="text-sm text-gray-600 mb-1">项目ID</div>
              <div className="text-lg font-semibold text-gray-900">
                #{currentProject.id}
              </div>
            </div>
          </div>
        </div>
      </Card>
    </div>
  );
};

export default BasicInfo;