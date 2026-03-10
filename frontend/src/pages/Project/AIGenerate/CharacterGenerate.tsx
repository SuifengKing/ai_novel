/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';
import Loading from '@/components/common/Loading';
import toast from '@/utils/toast';
import AIGenerateConfigPanel from '@/components/features/AIGenerate/AIGenerateConfigPanel';
import { useCharacterStore } from '@/stores/characterStore';

/**
 * 角色AI生成页面
 * 用于生成角色并回显到编辑器
 */
export default function CharacterGenerate() {
  const { projectId } = useParams<{ projectId: string }>();
  const navigate = useNavigate();
  const { createCharacter } = useCharacterStore();
  const [isGenerating, setIsGenerating] = useState(false);
  const [isSaving, setIsSaving] = useState(false);
  const [generatedData, setGeneratedData] = useState<any>({
    name: '',
    age: '',
    appearance: '',
    personality: '',
    background_story: '',
    abilities: '',
    growth_arc: '',
    relationships: '',
    others: '',
  });

  // 处理生成结果
  // 注意：aiService.generateCharacter 返回的已经是角色数据对象本身
  // 不需要再取 .data（api 响应拦截器已经处理了一层，aiService 又取了 data）
  const handleGenerate = (result: any) => {
    setGeneratedData({
      name: result.name || '',
      age: result.age || '',
      appearance: result.appearance || '',
      personality: result.personality || '',
      background_story: result.background_story || '',
      abilities: result.abilities || '',
      growth_arc: result.growth_arc || '',
      relationships: typeof result.relationships === 'string' ? result.relationships : JSON.stringify(result.relationships || ''),
      others: result.others || '',
    });
  };

  // 应用生成的结果
  const handleApply = async () => {
    if (!projectId) {
      toast.error('项目ID无效');
      return;
    }

    setIsSaving(true);
    try {
      await createCharacter(Number(projectId), generatedData);
      toast.success('创建成功');
      navigate(`/project/${projectId}/character`);
    } catch (error) {
      toast.error('创建失败');
      console.error('创建角色失败:', error);
    } finally {
      setIsSaving(false);
    }
  };

  // 取消生成
  const handleCancel = () => {
    navigate(`/project/${projectId}/character`);
  };

  // 更新生成数据
  const updateField = (field: string, value: string) => {
    setGeneratedData({ ...generatedData, [field]: value });
  };

  return (
    <div className="h-full flex flex-col bg-gradient-to-br from-slate-50 via-blue-50 to-purple-50 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900">
      {/* 头部 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200/50 dark:border-gray-700/50 bg-white/80 dark:bg-gray-800/80 backdrop-blur-md">
        <div className="flex items-center gap-3">
          <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg shadow-lg shadow-blue-500/25">
            <span className="text-2xl">👤</span>
          </div>
          <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-400 dark:to-purple-400 bg-clip-text text-transparent">
            AI生成角色
          </h1>
        </div>
        <div className="flex gap-2">
          <Button 
            variant="text" 
            onClick={handleCancel}
            disabled={isGenerating || isSaving}
          >
            取消
          </Button>
          {generatedData.name && (
            <Button 
              onClick={handleApply} 
              disabled={isGenerating || isSaving}
              className="bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600 shadow-lg shadow-blue-500/25"
            >
              {isSaving ? '保存中...' : '应用并返回'}
            </Button>
          )}
        </div>
      </div>

      {/* AI配置面板 */}
      <div className="px-6 py-4 border-b border-gray-200/50 dark:border-gray-700/50 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm">
        <AIGenerateConfigPanel
          generateType="character"
          projectId={Number(projectId)}
          onGenerate={handleGenerate}
          isGenerating={isGenerating}
          setIsGenerating={setIsGenerating}
        />
      </div>

      {/* 编辑区域 */}
      <div className="flex-1 p-6 min-h-[600px]">
        {isGenerating ? (
          <div className="flex items-center justify-center h-full">
            <div className="text-center">
              <div className="relative inline-block mb-6">
                <div className="absolute inset-0 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full blur-2xl opacity-20 animate-pulse"></div>
                <div className="relative bg-gradient-to-br from-blue-100 to-purple-100 dark:from-blue-900/30 dark:to-purple-900/30 rounded-full p-8">
                  <span className="text-6xl">🤖</span>
                </div>
              </div>
              <Loading />
              <p className="mt-4 text-gray-500 dark:text-gray-400">
                正在生成角色档案...
              </p>
            </div>
          </div>
        ) : generatedData.name ? (
          <div className="max-w-4xl mx-auto space-y-6">
            <Card className="bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-lg p-6">
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">角色名称</label>
                  <input
                    type="text"
                    className="w-full px-4 py-2 border border-gray-200 dark:border-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 dark:bg-gray-900 dark:text-white"
                    value={generatedData.name}
                    onChange={(e) => updateField('name', e.target.value)}
                  />
                </div>
                <div>
                  <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">年龄</label>
                  <input
                    type="text"
                    className="w-full px-4 py-2 border border-gray-200 dark:border-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 dark:bg-gray-900 dark:text-white"
                    value={generatedData.age}
                    onChange={(e) => updateField('age', e.target.value)}
                  />
                </div>
              </div>
              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">外貌描述</label>
                <textarea
                  className="w-full px-4 py-2 border border-gray-200 dark:border-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 dark:bg-gray-900 dark:text-white resize-none"
                  rows={3}
                  value={generatedData.appearance}
                  onChange={(e) => updateField('appearance', e.target.value)}
                />
              </div>
              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">性格特征</label>
                <textarea
                  className="w-full px-4 py-2 border border-gray-200 dark:border-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 dark:bg-gray-900 dark:text-white resize-none"
                  rows={3}
                  value={generatedData.personality}
                  onChange={(e) => updateField('personality', e.target.value)}
                />
              </div>
              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">故事背景</label>
                <textarea
                  className="w-full px-4 py-2 border border-gray-200 dark:border-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 dark:bg-gray-900 dark:text-white resize-none"
                  rows={3}
                  value={generatedData.background_story}
                  onChange={(e) => updateField('background_story', e.target.value)}
                />
              </div>
              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">能力描述</label>
                <textarea
                  className="w-full px-4 py-2 border border-gray-200 dark:border-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 dark:bg-gray-900 dark:text-white resize-none"
                  rows={3}
                  value={generatedData.abilities}
                  onChange={(e) => updateField('abilities', e.target.value)}
                />
              </div>
              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">成长弧线</label>
                <textarea
                  className="w-full px-4 py-2 border border-gray-200 dark:border-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 dark:bg-gray-900 dark:text-white resize-none"
                  rows={3}
                  value={generatedData.growth_arc}
                  onChange={(e) => updateField('growth_arc', e.target.value)}
                />
              </div>
              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">人物关系</label>
                <textarea
                  className="w-full px-4 py-2 border border-gray-200 dark:border-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 dark:bg-gray-900 dark:text-white resize-none"
                  rows={3}
                  value={generatedData.relationships}
                  onChange={(e) => updateField('relationships', e.target.value)}
                />
              </div>
              <div>
                <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">其他信息</label>
                <textarea
                  className="w-full px-4 py-2 border border-gray-200 dark:border-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 dark:bg-gray-900 dark:text-white resize-none"
                  rows={3}
                  value={generatedData.others}
                  onChange={(e) => updateField('others', e.target.value)}
                  placeholder="其他补充信息"
                />
              </div>
            </Card>
          </div>
        ) : (
          <div className="flex items-center justify-center h-full">
            <div className="text-center">
              <div className="relative inline-block mb-6">
                <div className="absolute inset-0 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full blur-2xl opacity-20 animate-pulse"></div>
                <div className="relative bg-gradient-to-br from-blue-100 to-purple-100 dark:from-blue-900/30 dark:to-purple-900/30 rounded-full p-8">
                  <span className="text-6xl">🤖</span>
                </div>
              </div>
              <p className="text-gray-500 dark:text-gray-400 text-lg">
                在上方配置AI参数后点击生成按钮
              </p>
              <p className="text-sm text-gray-400 dark:text-gray-500 mt-2">
                AI将根据世界观和故事需求创建丰满立体的角色档案
              </p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}