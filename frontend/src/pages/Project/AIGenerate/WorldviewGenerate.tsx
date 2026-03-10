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
import { worldviewService } from '@/services/worldviewService';

/**
 * 世界观AI生成页面
 * 用于生成世界观并回显到编辑器
 */
export default function WorldviewGenerate() {
  const { projectId } = useParams<{ projectId: string }>();
  const navigate = useNavigate();
  const [isGenerating, setIsGenerating] = useState(false);
  const [isSaving, setIsSaving] = useState(false);
  const [generatedData, setGeneratedData] = useState<any>(null);
  const [activeTab, setActiveTab] = useState('era_background');
  const [splitRatio, setSplitRatio] = useState(60);

  const tabs = [
    { key: 'era_background', label: '时代背景', icon: '🏛️' },
    { key: 'geography', label: '地理环境', icon: '🗺️' },
    { key: 'social_structure', label: '社会结构', icon: '🏛️' },
    { key: 'culture_customs', label: '文化风俗', icon: '🎭' },
    { key: 'internal_rules', label: '内部逻辑规则', icon: '⚙️' },
    { key: 'others', label: '其他信息', icon: '📋' },
  ];

  // 处理生成结果
  // 注意：aiService.generateWorldview 返回的已经是世界观数据对象本身
  // 不需要再取 .data（api 响应拦截器已经处理了一层，aiService 又取了 data）
  const handleGenerate = (result: any) => {
    setGeneratedData(result);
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
      await worldviewService.createWorldview(Number(projectId), {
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

  return (
    <div className="h-full flex flex-col bg-gradient-to-br from-slate-50 via-blue-50 to-purple-50 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900">
      {/* 头部 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200/50 dark:border-gray-700/50 bg-white/80 dark:bg-gray-800/80 backdrop-blur-md">
        <div className="flex items-center gap-3">
          <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg shadow-lg shadow-blue-500/25">
            <span className="text-2xl">🌍</span>
          </div>
          <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-400 dark:to-purple-400 bg-clip-text text-transparent">
            AI生成世界观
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
          generateType="worldview"
          projectId={Number(projectId)}
          onGenerate={handleGenerate}
          isGenerating={isGenerating}
          setIsGenerating={setIsGenerating}
        />
      </div>

      {/* 标签页 */}
      <div className="border-b border-gray-200/50 dark:border-gray-700/50 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm px-6">
        <nav className="flex space-x-1">
          {tabs.map((tab) => (
            <button
              key={tab.key}
              className={`py-3 px-4 border-b-2 font-medium text-sm flex items-center gap-2 transition-colors ${
                activeTab === tab.key
                  ? 'border-blue-500 text-blue-600 dark:text-blue-400 bg-gradient-to-r from-blue-50 to-purple-50 dark:from-blue-900/30 dark:to-purple-900/30 rounded-t-lg'
                  : 'border-transparent text-gray-500 dark:text-gray-400 hover:text-gray-700 dark:hover:text-gray-200 hover:bg-gradient-to-r hover:from-blue-50 hover:to-purple-50 dark:hover:from-blue-900/30 dark:hover:to-purple-900/30'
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
              <div className="relative inline-block mb-6">
                <div className="absolute inset-0 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full blur-2xl opacity-20 animate-pulse"></div>
                <div className="relative bg-gradient-to-br from-blue-100 to-purple-100 dark:from-blue-900/30 dark:to-purple-900/30 rounded-full p-8">
                  <span className="text-6xl">🤖</span>
                </div>
              </div>
              <Loading />
              <p className="mt-4 text-gray-500 dark:text-gray-400">
                正在生成世界观...
              </p>
            </div>
          </div>
        ) : generatedData ? (
          <div className="flex border border-gray-200/50 dark:border-gray-700/50 rounded-xl overflow-hidden flex-1 min-h-[550px] bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm shadow-lg">
            {/* 左侧编辑器 */}
            <div
              className="flex flex-col bg-white dark:bg-gray-900 flex-shrink-0"
              style={{ width: `${splitRatio}%` }}
            >
              <div className="px-4 py-2 bg-gradient-to-r from-blue-50 to-purple-50 dark:from-blue-900/30 dark:to-purple-900/30 border-b border-gray-200 dark:border-gray-700 flex-shrink-0">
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
              className="w-1 bg-gray-200 dark:bg-gray-700 cursor-col-resize hover:bg-gradient-to-b hover:from-blue-400 hover:to-purple-400 dark:hover:from-blue-600 dark:hover:to-purple-600 transition-colors flex items-center justify-center flex-shrink-0"
              onMouseDown={() => {
                const handleMouseMove = (e: MouseEvent) => {
                  const container = document.getElementById('split-container');
                  if (container) {
                    const rect = container.getBoundingClientRect();
                    const newRatio = ((e.clientX - rect.left) / rect.width) * 100;
                    if (newRatio >= 20 && newRatio <= 80) {
                      setSplitRatio(newRatio);
                    }
                  }
                };
                const handleMouseUp = () => {
                  document.removeEventListener('mousemove', handleMouseMove);
                  document.removeEventListener('mouseup', handleMouseUp);
                };
                document.addEventListener('mousemove', handleMouseMove);
                document.addEventListener('mouseup', handleMouseUp);
              }}
            >
              <div className="w-0.5 h-8 bg-gradient-to-b from-blue-400 to-purple-400 dark:from-blue-500 dark:to-purple-500 rounded" />
            </div>

            {/* 右侧预览 */}
            <div
              className="flex flex-col bg-white dark:bg-gray-800 overflow-auto flex-shrink-0"
              style={{ width: `${100 - splitRatio}%` }}
            >
              <div className="px-4 py-2 bg-gradient-to-r from-blue-50 to-purple-50 dark:from-blue-900/30 dark:to-purple-900/30 border-b border-gray-200 dark:border-gray-700 flex-shrink-0">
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
                AI将根据项目信息生成完整的世界观设定
              </p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}