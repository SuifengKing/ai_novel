/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import Button from '@/components/common/Button';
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
  const handleGenerate = (result: any) => {
    const data = result.data || {};
    setGeneratedData({
      name: data.name || '',
      age: data.age || '',
      appearance: data.appearance || '',
      personality: data.personality || '',
      background_story: data.background_story || '',
      abilities: data.abilities || '',
      growth_arc: data.growth_arc || '',
      relationships: typeof data.relationships === 'string' ? data.relationships : JSON.stringify(data.relationships || ''),
      others: data.others || '',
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
      // 直接调用API创建角色
      await createCharacter(Number(projectId), {
        name: generatedData.name || '新角色',
        age: generatedData.age ? Number(generatedData.age) : undefined,
        appearance: generatedData.appearance || '',
        personality: generatedData.personality || '',
        background_story: generatedData.background_story || '',
        abilities: generatedData.abilities || '',
        growth_arc: generatedData.growth_arc || '',
        relationships: generatedData.relationships || undefined,
      });
      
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

  return (
    <div className="h-full flex flex-col bg-white dark:bg-gray-800 rounded-lg shadow-lg">
      {/* 头部 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200 dark:border-gray-700">
        <Button variant="text" onClick={handleCancel} disabled={isGenerating || isSaving}>
          ← 返回
        </Button>
        <h1 className="text-xl font-bold text-gray-900 dark:text-white">AI角色生成</h1>
        <Button onClick={handleApply} disabled={isGenerating || isSaving}>
          {isSaving ? '保存中...' : '应用并返回'}
        </Button>
      </div>

      {/* AI配置面板 */}
      <div className="px-6 py-4 border-b border-gray-200 dark:border-gray-700">
        <AIGenerateConfigPanel
          generateType="character"
          projectId={Number(projectId)}
          onGenerate={handleGenerate}
          isGenerating={isGenerating}
          setIsGenerating={setIsGenerating}
        />
      </div>

      {/* 编辑区域 */}
      <div className="flex-1 p-6 overflow-auto">
        {isGenerating ? (
          <div className="flex items-center justify-center h-full">
            <div className="text-center">
              <div className="inline-block w-8 h-8 border-4 border-blue-500 border-t-transparent rounded-full animate-spin mb-4"></div>
              <p className="text-gray-500 dark:text-gray-400">正在生成角色...</p>
            </div>
          </div>
        ) : (
          <div className="max-w-4xl mx-auto space-y-6">
            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                角色名称
              </label>
              <input
                type="text"
                className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white"
                value={generatedData.name}
                onChange={(e) => setGeneratedData({ ...generatedData, name: e.target.value })}
                placeholder="输入角色名称"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                年龄
              </label>
              <input
                type="text"
                className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white"
                value={generatedData.age}
                onChange={(e) => setGeneratedData({ ...generatedData, age: e.target.value })}
                placeholder="输入年龄"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                外貌描述
              </label>
              <textarea
                rows={4}
                className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white resize-none"
                value={generatedData.appearance}
                onChange={(e) => setGeneratedData({ ...generatedData, appearance: e.target.value })}
                placeholder="描述角色的外貌特征"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                性格特点
              </label>
              <textarea
                rows={4}
                className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white resize-none"
                value={generatedData.personality}
                onChange={(e) => setGeneratedData({ ...generatedData, personality: e.target.value })}
                placeholder="描述角色的性格特点"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                背景故事
              </label>
              <textarea
                rows={6}
                className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white resize-none"
                value={generatedData.background_story}
                onChange={(e) => setGeneratedData({ ...generatedData, background_story: e.target.value })}
                placeholder="描述角色的背景故事"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                能力/技能
              </label>
              <textarea
                rows={4}
                className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white resize-none"
                value={generatedData.abilities}
                onChange={(e) => setGeneratedData({ ...generatedData, abilities: e.target.value })}
                placeholder="描述角色的能力或技能"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                成长弧线
              </label>
              <textarea
                rows={4}
                className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white resize-none"
                value={generatedData.growth_arc}
                onChange={(e) => setGeneratedData({ ...generatedData, growth_arc: e.target.value })}
                placeholder="描述角色的成长弧线"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                人物关系
              </label>
              <textarea
                rows={4}
                className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white resize-none font-mono text-sm"
                value={generatedData.relationships}
                onChange={(e) => setGeneratedData({ ...generatedData, relationships: e.target.value })}
                placeholder="描述人物关系（支持JSON格式）"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                其他信息
              </label>
              <textarea
                rows={4}
                className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white resize-none"
                value={generatedData.others}
                onChange={(e) => setGeneratedData({ ...generatedData, others: e.target.value })}
                placeholder="其他补充信息"
              />
            </div>
          </div>
        )}
      </div>
    </div>
  );
}