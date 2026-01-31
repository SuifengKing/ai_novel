/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import rehypeHighlight from 'rehype-highlight';
import 'highlight.js/styles/github-dark.css';
import Button from '@/components/common/Button';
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
    <div className="h-full flex flex-col bg-white dark:bg-gray-800 rounded-lg shadow-lg">
      {/* 头部 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200 dark:border-gray-700">
        <Button variant="text" onClick={handleCancel} disabled={isGenerating || isSaving}>
          ← 返回
        </Button>
        <h1 className="text-xl font-bold text-gray-900 dark:text-white">AI细纲生成</h1>
        <Button onClick={handleApply} disabled={isGenerating || isSaving}>
          {isSaving ? '保存中...' : '应用并返回'}
        </Button>
      </div>

      {/* AI配置面板 */}
      <div className="px-6 py-4 border-b border-gray-200 dark:border-gray-700">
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
      <div className="flex border-b border-gray-200 dark:border-gray-700">
        <button
          className={`px-6 py-3 font-medium text-sm transition-colors ${
            activeTab === 'edit'
              ? 'text-blue-600 border-b-2 border-blue-600 dark:text-blue-400 dark:border-blue-400'
              : 'text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-gray-200'
          }`}
          onClick={() => setActiveTab('edit')}
        >
          编辑
        </button>
        <button
          className={`px-6 py-3 font-medium text-sm transition-colors ${
            activeTab === 'preview'
              ? 'text-blue-600 border-b-2 border-blue-600 dark:text-blue-400 dark:border-blue-400'
              : 'text-gray-600 hover:text-gray-900 dark:text-gray-400 dark:hover:text-gray-200'
          }`}
          onClick={() => setActiveTab('preview')}
        >
          预览
        </button>
      </div>

      {/* 编辑区域 */}
      <div className="flex-1 min-h-[550px] overflow-auto">
        {isGenerating ? (
          <div className="flex items-center justify-center h-full">
            <div className="text-center">
              <div className="inline-block w-8 h-8 border-4 border-blue-500 border-t-transparent rounded-full animate-spin mb-4"></div>
              <p className="text-gray-500 dark:text-gray-400">正在生成细纲...</p>
            </div>
          </div>
        ) : (
          <div className="h-full flex border border-gray-200 dark:border-gray-700 rounded-lg overflow-hidden">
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
        )}
      </div>
    </div>
  );
}