/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import rehypeHighlight from 'rehype-highlight';
import 'highlight.js/styles/github-dark.css';
import Button from '@/components/common/Button';
import Loading from '@/components/common/Loading';
import toast from '@/utils/toast';
import AIGenerateConfigPanel from '@/components/features/AIGenerate/AIGenerateConfigPanel';
import { useDetailedOutlineStore } from '@/stores/detailedOutlineStore';

/**
 * 细纲AI生成页面
 * 用于生成细纲并回显到编辑器
 */
export default function DetailedOutlineGenerate() {
  const { projectId } = useParams<{ projectId: string }>();
  const navigate = useNavigate();
  const { createDetailedOutline } = useDetailedOutlineStore();
  const [isGenerating, setIsGenerating] = useState(false);
  const [isSaving, setIsSaving] = useState(false);
  const [generatedData, setGeneratedData] = useState<string>('');
  const [activeTab, setActiveTab] = useState<'edit' | 'preview'>('edit');
  const [chapterCount, setChapterCount] = useState(3);

  // 处理生成结果
  // 注意：aiService.generateDetailedOutline 返回的是 { content: "..." } 格式
  // 后端 DetailedOutlineGeneratorResponse 定义了 content 字段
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
      // 直接调用API创建细纲
      await createDetailedOutline(Number(projectId), {
        title: 'AI生成的细纲',
        content: generatedData,
        outline_id: undefined,
      });
      
      toast.success('创建成功');
      navigate(`/project/${projectId}/detailed-outline`);
    } catch (error) {
      toast.error('创建失败');
      console.error('创建细纲失败:', error);
    } finally {
      setIsSaving(false);
    }
  };

  // 取消生成
  const handleCancel = () => {
    navigate(`/project/${projectId}/detailed-outline`);
  };

  return (
    <div className="h-full flex flex-col bg-gradient-to-br from-slate-50 via-blue-50 to-purple-50 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900">
      {/* 头部 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200/50 dark:border-gray-700/50 bg-white/80 dark:bg-gray-800/80 backdrop-blur-md">
        <div className="flex items-center gap-3">
          <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg shadow-lg shadow-blue-500/25">
            <span className="text-2xl">📝</span>
          </div>
          <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-400 dark:to-purple-400 bg-clip-text text-transparent">
            AI生成细纲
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
          generateType="detailed-outline"
          projectId={Number(projectId)}
          extraParams={{ chapter_count: chapterCount }}
          onGenerate={handleGenerate}
          isGenerating={isGenerating}
          setIsGenerating={setIsGenerating}
        />
      </div>

      {/* 标签页 */}
      <div className="flex border-b border-gray-200/50 dark:border-gray-700/50 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm px-6">
        <button
          className={`px-4 py-3 font-medium text-sm transition-colors ${
            activeTab === 'edit'
              ? 'text-blue-600 border-b-2 border-blue-600 dark:text-blue-400 dark:border-blue-400 bg-gradient-to-r from-blue-50 to-purple-50 dark:from-blue-900/30 dark:to-purple-900/30 rounded-t-lg'
              : 'text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-gray-200 hover:bg-gradient-to-r hover:from-blue-50 hover:to-purple-50 dark:hover:from-blue-900/30 dark:hover:to-purple-900/30'
          }`}
          onClick={() => setActiveTab('edit')}
        >
          编辑
        </button>
        <button
          className={`px-4 py-3 font-medium text-sm transition-colors ${
            activeTab === 'preview'
              ? 'text-blue-600 border-b-2 border-blue-600 dark:text-blue-400 dark:border-blue-400 bg-gradient-to-r from-blue-50 to-purple-50 dark:from-blue-900/30 dark:to-purple-900/30 rounded-t-lg'
              : 'text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-gray-200 hover:bg-gradient-to-r hover:from-blue-50 hover:to-purple-50 dark:hover:from-blue-900/30 dark:hover:to-purple-900/30'
          }`}
          onClick={() => setActiveTab('preview')}
        >
          预览
        </button>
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
                正在生成细纲...
              </p>
            </div>
          </div>
        ) : generatedData ? (
          <div className="h-full border border-gray-200/50 dark:border-gray-700/50 rounded-xl overflow-hidden flex-1 min-h-[550px] bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm shadow-lg">
            {activeTab === 'edit' ? (
              <textarea
                className="flex-1 w-full p-6 border-none resize-none focus:outline-none dark:bg-gray-900 dark:text-white font-mono text-sm leading-relaxed"
                value={generatedData}
                onChange={(e) => setGeneratedData(e.target.value)}
                placeholder="在上方配置AI参数后点击生成按钮，生成后可直接在此编辑..."
              />
            ) : (
              <div className="flex-1 p-6 overflow-auto prose prose-sm dark:prose-invert max-w-none">
                <ReactMarkdown
                  remarkPlugins={[remarkGfm]}
                  rehypePlugins={[rehypeHighlight]}
                >
                  {generatedData}
                </ReactMarkdown>
              </div>
            )}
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
                AI将根据大纲创建详细的章节细纲内容
              </p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}