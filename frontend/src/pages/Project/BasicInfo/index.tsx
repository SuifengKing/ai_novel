import React, { useState } from 'react';
import { FolderOpen, Calendar, Hash, Sparkles, Edit3, Save, X } from 'lucide-react';
import { useProjectStore } from '@/stores/projectStore';
import { Button } from '@/components/common/Button';
import { Input } from '@/components/common/Input';
import { Card } from '@/components/common/Card';
import { useUIStore } from '@/stores/uiStore';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import rehypeHighlight from 'rehype-highlight';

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

  const [isEditing, setIsEditing] = useState(false);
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
      setIsEditing(false);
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

  // 处理取消编辑
  const handleCancel = () => {
    if (currentProject) {
      setFormData({
        name: currentProject.name,
        theme: currentProject.theme,
        genre: currentProject.genre,
        description: currentProject.description,
      });
    }
    setIsEditing(false);
  };

  // 处理开始编辑
  const handleEdit = () => {
    setIsEditing(true);
  };

  if (!currentProject) {
    return <div className="text-gray-500">加载中...</div>;
  }

  return (
    <div className="space-y-6">
      <div>
        <div className="flex items-center justify-between mb-2">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg shadow-lg shadow-blue-500/25">
              <FolderOpen className="w-6 h-6 text-white" />
            </div>
            <h2 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-400 dark:to-purple-400 bg-clip-text text-transparent">
              基础信息
            </h2>
          </div>
          {!isEditing && (
            <Button 
              variant="text" 
              onClick={handleEdit} 
              className="text-gray-600 dark:text-gray-300 hover:text-gray-900 dark:hover:text-white"
            >
              <Edit3 className="w-4 h-4 mr-2" />
              编辑
            </Button>
          )}
        </div>
        <p className="text-gray-600 dark:text-gray-400 ml-11">编辑项目的基本信息</p>
      </div>

      <Card className="bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-lg">
        <div className="p-6">
          <div className="space-y-6">
            {/* 项目名称 */}
            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
                项目名称 <span className="text-red-500">*</span>
              </label>
              {isEditing ? (
                <Input
                  type="text"
                  placeholder="输入项目名称"
                  value={formData.name}
                  onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                  className="bg-gray-50 dark:bg-gray-900 border-gray-200 dark:border-gray-700 focus:ring-2 focus:ring-blue-500"
                />
              ) : (
                <div className="p-3 bg-gray-50 dark:bg-gray-900 rounded-lg border border-gray-200 dark:border-gray-700">
                  <p className="text-gray-900 dark:text-white">{currentProject.name}</p>
                </div>
              )}
            </div>

            {/* 主题设定 */}
            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
                主题设定
              </label>
              {isEditing ? (
                <Input
                  type="text"
                  placeholder="输入主题设定"
                  value={formData.theme}
                  onChange={(e) => setFormData({ ...formData, theme: e.target.value })}
                  className="bg-gray-50 dark:bg-gray-900 border-gray-200 dark:border-gray-700 focus:ring-2 focus:ring-blue-500"
                />
              ) : (
                <div className="p-3 bg-gray-50 dark:bg-gray-900 rounded-lg border border-gray-200 dark:border-gray-700">
                  <p className="text-gray-900 dark:text-white">{currentProject.theme || '暂无主题设定'}</p>
                </div>
              )}
            </div>

            {/* 小说类型 */}
            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
                小说类型
              </label>
              {isEditing ? (
                <div className="relative">
                  <Input
                    type="text"
                    placeholder="输入小说类型,如:玄幻、都市、科幻等"
                    value={formData.genre}
                    onChange={(e) => setFormData({ ...formData, genre: e.target.value })}
                    className="bg-gray-50 dark:bg-gray-900 border-gray-200 dark:border-gray-700 focus:ring-2 focus:ring-blue-500"
                  />
                  {/* 快速选择标签 */}
                  <div className="flex flex-wrap gap-2 mt-2">
                    {['玄幻', '都市', '科幻', '武侠', '仙侠', '历史', '军事', '游戏', '灵异', '奇幻', '言情'].map((type) => (
                      <button
                        key={type}
                        type="button"
                        onClick={() => setFormData({ ...formData, genre: type })}
                        className="px-3 py-1 text-xs bg-gray-100 dark:bg-gray-800 hover:bg-blue-100 dark:hover:bg-blue-900 text-gray-700 dark:text-gray-300 rounded-full transition-colors"
                      >
                        {type}
                      </button>
                    ))}
                  </div>
                </div>
              ) : (
                <div className="p-3 bg-gray-50 dark:bg-gray-900 rounded-lg border border-gray-200 dark:border-gray-700">
                  <p className="text-gray-900 dark:text-white">{currentProject.genre || '暂未填写'}</p>
                </div>
              )}
            </div>

            {/* 项目描述 */}
            <div>
              <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
                项目描述
              </label>
              {isEditing ? (
                <textarea
                  className="w-full px-4 py-3 border border-gray-200 dark:border-gray-700 rounded-xl focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none bg-gray-50 dark:bg-gray-900 text-gray-900 dark:text-white placeholder-gray-400 dark:placeholder-gray-500 leading-relaxed font-mono text-sm"
                  rows={6}
                  placeholder="输入项目描述"
                  value={formData.description}
                  onChange={(e) => setFormData({ ...formData, description: e.target.value })}
                />
              ) : (
                <div className="p-4 bg-gray-50 dark:bg-gray-900 rounded-lg border border-gray-200 dark:border-gray-700">
                  <div className="prose prose-sm dark:prose-invert max-w-none">
                    {currentProject.description ? (
                      <ReactMarkdown remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeHighlight]}>
                        {currentProject.description}
                      </ReactMarkdown>
                    ) : (
                      <p className="text-gray-400 dark:text-gray-500">暂无描述</p>
                    )}
                  </div>
                </div>
              )}
            </div>
          </div>

          {/* 操作按钮 */}
          {isEditing && (
            <div className="flex justify-end gap-3 mt-6 pt-6 border-t border-gray-200/50 dark:border-gray-700/50">
              <Button 
                variant="text" 
                onClick={handleCancel} 
                disabled={loading} 
                className="text-gray-600 dark:text-gray-300 hover:text-gray-900 dark:hover:text-white"
              >
                <X className="w-4 h-4 mr-2" />
                取消
              </Button>
              <Button 
                variant="primary" 
                onClick={handleSubmit} 
                disabled={loading}
                className="bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600 shadow-lg shadow-blue-500/25"
              >
                <Save className="w-4 h-4 mr-2" />
                {loading ? '保存中...' : '保存'}
              </Button>
            </div>
          )}
        </div>
      </Card>

      {/* 项目统计信息 */}
      <Card className="bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-lg">
        <div className="p-6">
          <div className="flex items-center gap-3 mb-4">
            <div className="p-2 bg-gradient-to-r from-emerald-500 to-teal-500 rounded-lg shadow-md">
              <Sparkles className="w-5 h-5 text-white" />
            </div>
            <h3 className="text-lg font-semibold text-gray-900 dark:text-white">项目统计</h3>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="p-4 bg-gradient-to-br from-blue-50 to-purple-50 dark:from-blue-900/30 dark:to-purple-900/30 rounded-xl border border-blue-100 dark:border-blue-800/50 hover:shadow-md transition-shadow">
              <div className="flex items-center gap-2 mb-2">
                <Calendar className="w-4 h-4 text-blue-500 dark:text-blue-400" />
                <span className="text-xs font-medium text-gray-600 dark:text-gray-400">创建时间</span>
              </div>
              <div className="text-base font-semibold text-gray-900 dark:text-white">
                {new Date(currentProject.created_at).toLocaleDateString('zh-CN')}
              </div>
            </div>
            <div className="p-4 bg-gradient-to-br from-purple-50 to-pink-50 dark:from-purple-900/30 dark:to-pink-900/30 rounded-xl border border-purple-100 dark:border-purple-800/50 hover:shadow-md transition-shadow">
              <div className="flex items-center gap-2 mb-2">
                <Calendar className="w-4 h-4 text-purple-500 dark:text-purple-400" />
                <span className="text-xs font-medium text-gray-600 dark:text-gray-400">最后更新</span>
              </div>
              <div className="text-base font-semibold text-gray-900 dark:text-white">
                {new Date(currentProject.updated_at).toLocaleDateString('zh-CN')}
              </div>
            </div>
            <div className="p-4 bg-gradient-to-br from-amber-50 to-orange-50 dark:from-amber-900/30 dark:to-orange-900/30 rounded-xl border border-amber-100 dark:border-amber-800/50 hover:shadow-md transition-shadow">
              <div className="flex items-center gap-2 mb-2">
                <Hash className="w-4 h-4 text-amber-500 dark:text-amber-400" />
                <span className="text-xs font-medium text-gray-600 dark:text-gray-400">项目ID</span>
              </div>
              <div className="text-base font-semibold text-gray-900 dark:text-white">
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