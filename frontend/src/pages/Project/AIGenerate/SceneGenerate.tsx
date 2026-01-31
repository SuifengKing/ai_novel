/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import Button from '@/components/common/Button';
import toast from '@/utils/toast';
import AIGenerateConfigPanel from '@/components/features/AIGenerate/AIGenerateConfigPanel';
import { useSceneStore } from '@/stores/sceneStore';

/**
 * 场景AI生成页面
 * 用于生成场景并回显到编辑器
 */
export default function SceneGenerate() {
  const { projectId } = useParams<{ projectId: string }>();
  const navigate = useNavigate();
  const { createScene, fetchScenes } = useSceneStore();
  const [isGenerating, setIsGenerating] = useState(false);
  const [isSaving, setIsSaving] = useState(false);
  const [generatedData, setGeneratedData] = useState<any>({
    name: '',
    scene_type: '',
    description: '',
    others: '',
  });

  // 处理生成结果
  const handleGenerate = (result: any) => {
    const data = result.data?.scene || {};
    setGeneratedData({
      name: data.name || '',
      scene_type: data.scene_type || '',
      description: data.description || '',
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
      // 直接调用API创建场景
      await createScene(Number(projectId), {
        name: generatedData.name || '新场景',
        scene_type: generatedData.scene_type || '',
        description: generatedData.description || '',
        others: generatedData.others || '',
      });
      
      toast.success('创建成功');
      navigate(`/project/${projectId}/scene`);
    } catch (error) {
      toast.error('创建失败');
      console.error('创建场景失败:', error);
    } finally {
      setIsSaving(false);
    }
  };

  // 取消生成
  const handleCancel = () => {
    navigate(`/project/${projectId}/scene`);
  };

  return (
    <div className="h-full flex flex-col bg-white dark:bg-gray-800 rounded-lg shadow-lg">
      {/* 头部 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200 dark:border-gray-700">
        <Button variant="text" onClick={handleCancel} disabled={isGenerating || isSaving}>
          ← 返回
        </Button>
        <h1 className="text-xl font-bold text-gray-900 dark:text-white">AI场景生成</h1>
        <Button onClick={handleApply} disabled={isGenerating || isSaving}>
          {isSaving ? '保存中...' : '应用并返回'}
        </Button>
      </div>

      {/* AI配置面板 */}
      <div className="px-6 py-4 border-b border-gray-200 dark:border-gray-700">
        <AIGenerateConfigPanel
          generateType="scene"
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
              <p className="text-gray-500 dark:text-gray-400">正在生成场景...</p>
            </div>
          </div>
        ) : (
          <div className="max-w-4xl mx-auto space-y-6">
            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                场景名称
              </label>
              <input
                type="text"
                className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white"
                value={generatedData.name}
                onChange={(e) => setGeneratedData({ ...generatedData, name: e.target.value })}
                placeholder="输入场景名称"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                场景类型
              </label>
              <input
                type="text"
                className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white"
                value={generatedData.scene_type}
                onChange={(e) => setGeneratedData({ ...generatedData, scene_type: e.target.value })}
                placeholder="输入场景类型"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                场景描述
              </label>
              <textarea
                rows={8}
                className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white resize-none"
                value={generatedData.description}
                onChange={(e) => setGeneratedData({ ...generatedData, description: e.target.value })}
                placeholder="描述场景的详细内容"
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