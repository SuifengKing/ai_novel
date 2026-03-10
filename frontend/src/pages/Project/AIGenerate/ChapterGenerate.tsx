/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import Button from '@/components/common/Button';
import Loading from '@/components/common/Loading';
import Card from '@/components/common/Card';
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
  const { chapters, createChapter, updateChapter } = useChapterStore();
  const [isGenerating, setIsGenerating] = useState(false);
  const [isSaving, setIsSaving] = useState(false);
  const [generatedData, setGeneratedData] = useState<string>('');
  const [chapterNumber, setChapterNumber] = useState(1);

  // 处理生成结果
  // 注意：aiService.generateChapterStream 返回的是 { content: "..." } 格式
  // 后端 ChapterGeneratorResponse 定义了 content 字段
  const handleGenerate = (result: any) => {
    setGeneratedData(result.content || '');
  };

  // 应用生成的结果
  const handleApply = async () => {
    if (!projectId) {
      toast.error('项目ID无效');
      return;
    }

    setIsSaving(true);
    try {
      // 检查该章节序号是否已存在
      const existingChapter = chapters.find(c => c.chapter_number === chapterNumber);

      if (existingChapter) {
        // 如果已存在，更新现有章节
        await updateChapter(existingChapter.id, {
          title: `第${chapterNumber}章`,
          content: generatedData,
        });
        toast.success('更新成功');
      } else {
        // 如果不存在，创建新章节
        await createChapter(Number(projectId), {
          chapter_number: chapterNumber,
          title: `第${chapterNumber}章`,
          content: generatedData,
          status: 'draft',
        });
        toast.success('创建成功');
      }

      navigate(`/project/${projectId}/chapter`);
    } catch (error) {
      toast.error('保存失败');
      console.error('保存章节失败:', error);
    } finally {
      setIsSaving(false);
    }
  };

  // 取消生成
  const handleCancel = () => {
    navigate(`/project/${projectId}/chapter`);
  };

  return (
    <div className="h-full flex flex-col bg-gradient-to-br from-slate-50 via-blue-50 to-purple-50 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900">
      {/* 头部 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200/50 dark:border-gray-700/50 bg-white/80 dark:bg-gray-800/80 backdrop-blur-md">
        <div className="flex items-center gap-3">
          <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg shadow-lg shadow-blue-500/25">
            <span className="text-2xl">📖</span>
          </div>
          <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-400 dark:to-purple-400 bg-clip-text text-transparent">
            AI生成章节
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
          {generatedData && (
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
          generateType="chapter"
          projectId={Number(projectId)}
          extraParams={{ chapter_number: chapterNumber }}
          onGenerate={handleGenerate}
          isGenerating={isGenerating}
          setIsGenerating={setIsGenerating}
        />
      </div>

      {/* 章节序号输入 */}
      <div className="px-6 py-3 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-b border-gray-200/50 dark:border-gray-700/50">
        <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
          章节序号
        </label>
        <input
          type="number"
          min="1"
          className="w-32 px-4 py-2 border border-gray-200 dark:border-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 dark:bg-gray-900 dark:text-white"
          value={chapterNumber}
          onChange={(e) => setChapterNumber(Number(e.target.value))}
          disabled={isGenerating}
        />
        <p className="text-xs text-gray-500 dark:text-gray-400 mt-1">
          要生成第几章的内容（如果该章节已存在将更新内容）
        </p>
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
                正在生成章节...
              </p>
            </div>
          </div>
        ) : generatedData ? (
          <Card className="bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-lg p-6 h-full min-h-[550px]">
            <textarea
              className="w-full h-full p-4 border-none resize-none focus:outline-none dark:bg-gray-900 dark:text-white font-serif text-base leading-relaxed"
              value={generatedData}
              onChange={(e) => setGeneratedData(e.target.value)}
              placeholder="在上方配置AI参数后点击生成按钮，生成后可直接在此编辑..."
            />
          </Card>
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
                AI将根据细纲生成完整的章节正文内容
              </p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}