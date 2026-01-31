/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import rehypeHighlight from 'rehype-highlight';
import 'highlight.js/styles/github-dark.css';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';
import Loading from '@/components/common/Loading';
import toast from '@/utils/toast';
import AIGenerateConfigPanel from '@/components/features/AIGenerate/AIGenerateConfigPanel';

/**
 * 世界观AI生成页面
 * 用于生成世界观并回显到编辑器
 */
export default function WorldviewGenerate() {
  const { projectId } = useParams<{ projectId: string }>();
  const navigate = useNavigate();
  const [isGenerating, setIsGenerating] = useState(false);
  const [generatedData, setGeneratedData] = useState<any>(null);
  const [activeTab, setActiveTab] = useState('era_background');
  const [splitRatio, setSplitRatio] = useState(60);
  const [isDragging, setIsDragging] = useState(false);

  const tabs = [
    { key: 'era_background', label: '时代背景', icon: '🏛️' },
    { key: 'geography', label: '地理环境', icon: '🗺️' },
    { key: 'social_structure', label: '社会结构', icon: '🏛️' },
    { key: 'culture_customs', label: '文化风俗', icon: '🎭' },
    { key: 'internal_rules', label: '内部逻辑规则', icon: '⚙️' },
    { key: 'others', label: '其他信息', icon: '📋' },
  ];

  // 处理生成结果
  const handleGenerate = (result: any) => {
    setGeneratedData(result.data);
  };

  // 应用生成的结果并返回编辑器
  const handleApply = async () => {
    if (!generatedData || !projectId) {
      toast.error('没有可应用的结果');
      return;
    }

    setIsSaving(true);
    try {
      // 直接调用API创建世界观
      await createWorldview(Number(projectId), {
        version: 1,
        era_background: generatedData.era_background || '',
        geography: generatedData.geography || '',
        social_structure: generatedData.social_structure || '',
        culture_customs: generatedData.culture_customs || '',
        internal_rules: generatedData.internal_rules || '',
        others: generatedData.others || '',
        is_active: false,
      });
      
      toast.success('创建成功');
      navigate(`/project/${projectId}/worldview`);
    } catch (error) {
      toast.error('创建失败');
      console.error('创建世界观失败:', error);
    } finally {
      setIsSaving(false);
    }
  };

  // 取消生成
  const handleCancel = () => {
    navigate(`/project/${projectId}/worldview`);
  };

  // 拖拽分隔条处理
  const handleMouseDown = () => {
    setIsDragging(true);
  };

  return (
    <div className="h-full flex flex-col bg-white dark:bg-gray-800 rounded-lg shadow-lg">
      {/* 头部 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200 dark:border-gray-700">
        <Button variant="text" onClick={handleCancel} className="text-gray-600 dark:text-gray-300 hover:text-gray-900 dark:hover:text-white" disabled={isGenerating || isSaving}>
          ← 返回
        </Button>
        <div className="flex gap-2">
          {generatedData && (
            <Button onClick={handleApply} disabled={isGenerating || isSaving}>
              {isSaving ? '保存中...' : '应用并返回'}
            </Button>
          )}
        </div>
      </div>

      {/* AI配置面板（折叠式） */}
      <div className="px-6 py-4 border-b border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-900">
        <AIGenerateConfigPanel
          generateType="worldview"
          projectId={Number(projectId)}
          onGenerate={handleGenerate}
          isGenerating={isGenerating}
          setIsGenerating={setIsGenerating}
        />
      </div>

      {/* 标签页 */}
      <div className="border-b border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-900 px-6">
        <nav className="flex space-x-1">
          {tabs.map((tab) => (
            <button
              key={tab.key}
              className={`py-3 px-4 border-b-2 font-medium text-sm flex items-center gap-2 transition-colors ${
                activeTab === tab.key
                  ? 'border-blue-500 text-blue-600 dark:text-blue-400 bg-white dark:bg-gray-800 rounded-t-lg'
                  : 'border-transparent text-gray-500 dark:text-gray-400 hover:text-gray-700 dark:hover:text-gray-200 hover:bg-gray-100 dark:hover:bg-gray-800'
              }`}
              onClick={() => setActiveTab(tab.key)}
            >
              <span>{tab.icon}</span>
              <span>{tab.label}</span>
            </button>
          ))}
        </nav>
      </div>

      {/* 编辑区域 */}
      <div className="flex-1 p-6 min-h-[600px]">
        {isGenerating ? (
          <div className="flex items-center justify-center h-full">
            <div className="text-center">
              <Loading />
              <p className="mt-4 text-gray-500 dark:text-gray-400">
                正在生成世界观...
              </p>
            </div>
          </div>
        ) : generatedData ? (
          <div className="flex border border-gray-300 dark:border-gray-600 rounded-lg overflow-hidden flex-1 min-h-[550px]" id="split-container">
            {/* 左侧编辑器 */}
            <div
              className="flex flex-col bg-white dark:bg-gray-900 flex-shrink-0"
              style={{ width: `${splitRatio}%` }}
            >
              <div className="px-4 py-2 bg-gray-50 dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700 flex-shrink-0">
                <span className="text-sm font-medium text-gray-700 dark:text-gray-300">编辑</span>
              </div>
              <textarea
                className="flex-1 w-full p-4 resize-none focus:outline-none font-mono text-sm leading-relaxed dark:bg-gray-900 dark:text-white"
                value={generatedData[activeTab] || ''}
                onChange={(e) => setGeneratedData({ ...generatedData, [activeTab]: e.target.value })}
                placeholder={`${tabs.find((t) => t.key === activeTab)?.label}...`}
              />
            </div>

            {/* 可拖拽分隔条 */}
            <div
              className="w-1 bg-gray-200 dark:bg-gray-700 cursor-col-resize hover:bg-blue-400 dark:hover:bg-blue-600 transition-colors flex items-center justify-center flex-shrink-0"
              onMouseDown={handleMouseDown}
            >
              <div className="w-0.5 h-8 bg-gray-400 dark:bg-gray-500 rounded" />
            </div>

            {/* 右侧预览 */}
            <div
              className="flex flex-col bg-white dark:bg-gray-800 overflow-auto flex-shrink-0"
              style={{ width: `${100 - splitRatio}%` }}
            >
              <div className="px-4 py-2 bg-gray-50 dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700 flex-shrink-0">
                <span className="text-sm font-medium text-gray-700 dark:text-gray-300">预览</span>
              </div>
              <div className="flex-1 p-4 overflow-auto prose prose-sm dark:prose-invert max-w-none">
                {generatedData[activeTab] ? (
                  <ReactMarkdown
                    remarkPlugins={[remarkGfm]}
                    rehypePlugins={[rehypeHighlight]}
                  >
                    {generatedData[activeTab]}
                  </ReactMarkdown>
                ) : (
                  <div className="text-gray-400 dark:text-gray-500 text-sm">
                    暂无内容
                  </div>
                )}
              </div>
            </div>
          </div>
        ) : (
          <div className="flex items-center justify-center h-full">
            <div className="text-center">
              <div className="text-6xl mb-4">🤖</div>
              <p className="text-gray-500 dark:text-gray-400">
                在上方配置AI参数后点击生成按钮
              </p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}