/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import Button from '@/components/common/Button';
import toast from '@/utils/toast';
import AIGenerateConfigPanel from '@/components/features/AIGenerate/AIGenerateConfigPanel';
import { useChapterStore } from '@/stores/chapterStore';

/**
 * 章节AI生成页面
 * 用于生成章节并回显到编辑器
 */
export default function ChapterGenerate() {
  const { projectId } = useParams<{ projectId: string }>();
  const navigate = useNavigate();
  const { createChapter } = useChapterStore();
  const [isGenerating, setIsGenerating] = useState(false);
  const [isSaving, setIsSaving] = useState(false);
  const [generatedData, setGeneratedData] = useState<string>('');
  const [chapterNumber, setChapterNumber] = useState(1);

  // 处理生成结果
  const handleGenerate = (result: any) => {
    setGeneratedData(result.data?.content || '');
  };

  // 应用生成的结果
  const handleApply = async () => {
    if (!projectId) {
      toast.error('项目ID无效');
      return;
    }

    setIsSaving(true);
    try {
      // 直接调用API创建章节
      await createChapter(Number(projectId), {
        chapter_number: chapterNumber,
        title: `第${chapterNumber}章`,
        content: generatedData,
        status: 'draft',
      });
      
      toast.success('创建成功');
      navigate(`/project/${projectId}/chapter`);
    } catch (error) {
      toast.error('创建失败');
      console.error('创建章节失败:', error);
    } finally {
      setIsSaving(false);
    }
  };

  // 取消生成
  const handleCancel = () => {
    navigate(`/project/${projectId}/chapter`);
  };

  return (
    <div className="h-full flex flex-col bg-white dark:bg-gray-800 rounded-lg shadow-lg">
      {/* 头部 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200 dark:border-gray-700">
        <Button variant="text" onClick={handleCancel} disabled={isGenerating || isSaving}>
          ← 返回
        </Button>
        <h1 className="text-xl font-bold text-gray-900 dark:text-white">AI章节生成</h1>
        <Button onClick={handleApply} disabled={isGenerating || isSaving}>
          {isSaving ? '保存中...' : '应用并返回'}
        </Button>
      </div>

      {/* AI配置面板 */}
      <div className="px-6 py-4 border-b border-gray-200 dark:border-gray-700">
        <AIGenerateConfigPanel
          generateType="chapter"
          projectId={Number(projectId)}
          extraParams={{ chapter_number: chapterNumber }}
          onGenerate={handleGenerate}
          isGenerating={isGenerating}
          setIsGenerating={setIsGenerating}
        />
      </div>

      {/* 章节序号输入 */}
      <div className="px-6 py-3 bg-gray-50 dark:bg-gray-900 border-b border-gray-200 dark:border-gray-700">
        <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
          章节序号
        </label>
        <input
          type="number"
          min="1"
          className="w-32 px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white"
          value={chapterNumber}
          onChange={(e) => setChapterNumber(Number(e.target.value))}
          disabled={isGenerating}
        />
        <p className="text-xs text-gray-500 dark:text-gray-400 mt-1">
          要生成第几章的内容
        </p>
      </div>

      {/* 编辑区域 */}
      <div className="flex-1 min-h-[550px] overflow-auto">
        {isGenerating ? (
          <div className="flex items-center justify-center h-full">
            <div className="text-center">
              <div className="inline-block w-8 h-8 border-4 border-blue-500 border-t-transparent rounded-full animate-spin mb-4"></div>
              <p className="text-gray-500 dark:text-gray-400">正在生成章节...</p>
            </div>
          </div>
        ) : (
          <textarea
            className="w-full h-full p-6 border-none resize-none focus:outline-none dark:bg-gray-900 dark:text-white font-serif text-base leading-relaxed"
            value={generatedData}
            onChange={(e) => setGeneratedData(e.target.value)}
            placeholder="在上方配置AI参数后点击生成按钮，生成后可直接在此编辑..."
          />
        )}
      </div>
    </div>
  );
}