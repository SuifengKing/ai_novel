/* eslint-disable @typescript-eslint/no-unused-vars */
/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import rehypeHighlight from 'rehype-highlight';
import 'highlight.js/styles/github-dark.css';
import { useOutlineStore } from '@/stores/outlineStore';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';
import Loading from '@/components/common/Loading';
import { formatDate } from '@/utils/date';
import toast from '@/utils/toast';

/**
 * 大纲管理页面
 */
export default function Outline() {
  const { projectId } = useParams<{ projectId: string }>();
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState<'list' | 'editor'>('list');

  const {
    outlines,
    currentOutline,
    loading,
    error,
    fetchOutlines,
    fetchOutline,
    createOutline,
    updateOutline,
    deleteOutline,
    activateOutline,
    setCurrentOutline,
  } = useOutlineStore();

  // 加载大纲列表
  useEffect(() => {
    if (projectId) {
      fetchOutlines(Number(projectId));
    }
  }, [projectId, fetchOutlines]);

  // 显示错误
  useEffect(() => {
    if (error) {
      toast.error(error);
    }
  }, [error]);

  // 选择大纲
  const handleSelect = async (id: number) => {
    try {
      await fetchOutline(id);
      setActiveTab('editor');
    } catch (error) {
      toast.error('加载大纲失败');
    }
  };

  // 创建新大纲
  const handleCreate = () => {
    if (!projectId) return;

    // 创建一个临时的本地大纲对象，不调用API
    const tempOutline = {
      id: Date.now(), // 使用时间戳作为临时ID
      project_id: Number(projectId),
      content: '',
      structure: null,
      is_active: false,
      created_at: new Date().toISOString(),
      updated_at: new Date().toISOString(),
    };

    setCurrentOutline(tempOutline);
    setActiveTab('editor');
  };

  // 删除大纲
  const handleDelete = async (id: number) => {
    try {
      await deleteOutline(id);
      toast.success('删除成功');
    } catch (error) {
      toast.error('删除失败');
    }
  };

  // AI生成大纲
  const handleAIGenerate = () => {
    if (!projectId) return;
    navigate(`/project/${projectId}/generate/outline`);
  };

  // 激活大纲
  const handleActivate = async (id: number, e: React.MouseEvent) => {
    e.stopPropagation(); // 阻止点击卡片触发选择
    try {
      await activateOutline(id);
      toast.success('激活成功');
    } catch (error) {
      toast.error('激活失败');
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-full">
        <Loading />
      </div>
    );
  }

  return (
    <div className="h-full flex flex-col bg-gradient-to-br from-slate-50 via-blue-50 to-purple-50 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900">
      {/* 头部操作栏 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200/50 dark:border-gray-700/50 bg-white/80 dark:bg-gray-800/80 backdrop-blur-md">
        <div className="flex items-center gap-3">
          <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg shadow-lg shadow-blue-500/25">
            <span className="text-2xl">📋</span>
          </div>
          <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-400 dark:to-purple-400 bg-clip-text text-transparent">
            大纲管理
          </h1>
        </div>
        <div className="flex gap-2">
          <Button 
            variant="secondary" 
            onClick={handleAIGenerate}
            className="bg-gradient-to-r from-purple-100 to-pink-100 dark:from-purple-900/30 dark:to-pink-900/30 text-purple-700 dark:text-purple-300 hover:from-purple-200 hover:to-pink-200 dark:hover:from-purple-800/40 dark:hover:to-pink-800/40"
          >
            🤖 AI生成
          </Button>
          <Button 
            onClick={handleCreate}
            className="bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600 shadow-lg shadow-blue-500/25"
          >
            新建大纲
          </Button>
        </div>
      </div>

      {/* 内容区域 */}
      <div className="flex-1 overflow-auto p-6">
        {activeTab === 'list' && (
          <div className="grid grid-cols-1 gap-6">
            {outlines.map((outline) => (
              <Card
                key={outline.id}
                className="group cursor-pointer bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-lg hover:shadow-2xl hover:shadow-blue-500/25 transition-all duration-300 transform hover:-translate-y-1"
                onClick={() => handleSelect(outline.id)}
              >
                <div className="p-6">
                  <div className="flex justify-between items-start mb-4">
                    <div className="flex-1">
                      <div className="flex items-center gap-3 mb-3">
                        <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg shadow-md group-hover:shadow-lg transition-shadow">
                          <span className="text-2xl">📋</span>
                        </div>
                        <h3 className="text-lg font-bold text-gray-900 dark:text-white">
                          {outline.is_active ? '当前激活的大纲' : '历史大纲'}
                        </h3>
                      </div>
                      {outline.is_active ? (
                        <span className="inline-flex items-center gap-1.5 px-3 py-1 text-xs font-semibold text-white bg-gradient-to-r from-blue-500 to-cyan-500 rounded-full shadow-md">
                          已激活
                        </span>
                      ) : (
                        <Button
                          variant="secondary"
                          size="sm"
                          onClick={(e) => handleActivate(outline.id, e)}
                          className="bg-gradient-to-r from-green-100 to-emerald-100 dark:from-green-900/30 dark:to-emerald-900/30 text-green-700 dark:text-green-300 hover:from-green-200 hover:to-emerald-200 dark:hover:from-green-800/40 dark:hover:to-emerald-800/40 border-0"
                        >
                          激活
                        </Button>
                      )}
                    </div>
                    <Button
                      variant="danger"
                      size="sm"
                      onClick={(e) => {
                        e.stopPropagation();
                        handleDelete(outline.id);
                      }}
                    >
                      删除
                    </Button>
                  </div>
                  <div className="p-4 bg-gradient-to-br from-blue-50 to-purple-50 dark:from-blue-900/20 dark:to-purple-900/20 rounded-lg mb-3">
                    <p className="text-sm text-gray-700 dark:text-gray-300 line-clamp-4 whitespace-pre-wrap">
                      {outline.content}
                    </p>
                  </div>
                  <div className="mt-4 pt-4 border-t border-gray-200/50 dark:border-gray-700/50">
                    <p className="text-xs text-gray-500 dark:text-gray-400">
                      创建时间：{formatDate(outline.created_at)}
                    </p>
                  </div>
                </div>
              </Card>
            ))}
            {outlines.length === 0 && (
              <div className="text-center py-20 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm rounded-xl border-2 border-dashed border-gray-200/50 dark:border-gray-700/50">
                <div className="relative inline-block mb-6">
                  <div className="absolute inset-0 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full blur-2xl opacity-20 animate-pulse"></div>
                  <div className="relative bg-gradient-to-br from-blue-100 to-purple-100 dark:from-blue-900/30 dark:to-purple-900/30 rounded-full p-8">
                    <span className="text-6xl">📋</span>
                  </div>
                </div>
                <p className="text-gray-500 dark:text-gray-400 mb-2 text-lg">
                  暂无大纲
                </p>
                <p className="text-sm text-gray-400 dark:text-gray-500">
                  点击上方按钮创建第一个大纲
                </p>
              </div>
            )}
          </div>
        )}

        {activeTab === 'editor' && currentOutline && (
          <OutlineEditor
            outline={currentOutline}
            isNew={!outlines.find(o => o.id === currentOutline.id)}
            onUpdate={async (data) => {
              try {
                // 如果是新建的大纲（临时ID），先调用创建API
                if (!outlines.find(o => o.id === currentOutline.id)) {
                  const newOutline = await createOutline(Number(projectId), data);
                  setCurrentOutline(newOutline);
                } else {
                  // 否则调用更新API
                  await updateOutline(currentOutline.id, data);
                }
                toast.success('保存成功');
                // 保存成功后自动返回列表
                setActiveTab('list');
                setCurrentOutline(null);
                // 重新加载列表以获取最新数据
                fetchOutlines(Number(projectId));
              } catch (error) {
                toast.error('保存失败');
              }
            }}
            onBack={() => {
              setActiveTab('list');
              setCurrentOutline(null);
            }}
          />
        )}
      </div>
    </div>
  );
}

/**
 * 大纲编辑器组件
 */
interface OutlineEditorProps {
  outline: any;
  isNew: boolean;
  onUpdate: (data: any) => void;
  onBack: () => void;
}

function OutlineEditor({ outline, isNew, onUpdate, onBack }: OutlineEditorProps) {
  const [formData, setFormData] = useState(outline);
  const [splitRatio, setSplitRatio] = useState(60); // 左侧编辑器占比
  const [isDragging, setIsDragging] = useState(false);
  const [isEditing, setIsEditing] = useState(isNew); // 是否处于编辑模式

  const handleSave = async () => {
    await onUpdate(formData);
    setIsEditing(false); // 保存后切换到查看模式
  };

  const handleEdit = () => {
    setIsEditing(true);
  };

  // 拖拽分隔条处理
  const handleMouseDown = () => {
    setIsDragging(true);
  };

  useEffect(() => {
    const handleMouseMove = (e: MouseEvent) => {
      if (!isDragging) return;
      const container = document.getElementById('split-container');
      if (!container) return;
      const containerRect = container.getBoundingClientRect();
      const newLeftRatio = ((e.clientX - containerRect.left) / containerRect.width) * 100;
      // 限制在30%-70%之间
      setSplitRatio(Math.max(30, Math.min(70, newLeftRatio)));
    };

    const handleMouseUp = () => {
      setIsDragging(false);
    };

    if (isDragging) {
      document.addEventListener('mousemove', handleMouseMove);
      document.addEventListener('mouseup', handleMouseUp);
    }

    return () => {
      document.removeEventListener('mousemove', handleMouseMove);
      document.removeEventListener('mouseup', handleMouseUp);
    };
  }, [isDragging]);

  // 计算字数统计
  const calculateStats = (text: string | undefined) => {
    if (!text) return { chars: 0, chinese: 0, english: 0 };
    
    const chars = text.length;
    const chinese = (text.match(/[\u4e00-\u9fa5\u3000-\u303f\uff00-\uffef]/g) || []).length;
    const english = (text.match(/[a-zA-Z]+/g) || []).length;
    
    return { chars, chinese, english };
  };

  const stats = calculateStats(formData.content);

  return (
    <div className="h-full flex flex-col bg-white dark:bg-gray-800 rounded-lg shadow-lg">
      {/* 头部 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200 dark:border-gray-700">
        <Button variant="text" onClick={onBack} className="text-gray-600 dark:text-gray-300 hover:text-gray-900 dark:hover:text-white">
          ← 返回列表
        </Button>
        <div className="flex gap-2">
          {!isEditing && !isNew && (
            <Button onClick={handleEdit}>编辑</Button>
          )}
          {isEditing && (
            <Button onClick={handleSave}>
              {isNew ? '创建并保存' : '保存'}
            </Button>
          )}
        </div>
      </div>

      {/* 内容区域 */}
      <div className="flex-1 p-6 min-h-[600px]">
        {/* 编辑模式:左右分栏 */}
        {isEditing && (
          <div className="flex border border-gray-300 dark:border-gray-600 rounded-lg overflow-hidden flex-1 min-h-[550px]" id="split-container">
              {/* 左侧编辑器 */}
              <div
                className="flex flex-col bg-white dark:bg-gray-900 flex-shrink-0"
                style={{ width: `${splitRatio}%` }}
              >
                <div className="px-4 py-2 bg-gray-50 dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700 flex justify-between items-center flex-shrink-0">
                  <span className="text-sm font-medium text-gray-700 dark:text-gray-300">编辑</span>
                  <span className="text-xs text-gray-500 dark:text-gray-400">
                    字符: {stats.chars} | 中文: {stats.chinese} | 英文: {stats.english}
                  </span>
                </div>
                <textarea
                  className="flex-1 w-full p-4 resize-none focus:outline-none font-mono text-sm leading-relaxed dark:bg-gray-900 dark:text-white"
                  value={formData.content || ''}
                  onChange={(e) => setFormData({ ...formData, content: e.target.value })}
                  placeholder="请输入大纲内容，支持Markdown格式..."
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
                  {formData.content ? (
                    <ReactMarkdown
                      remarkPlugins={[remarkGfm]}
                      rehypePlugins={[rehypeHighlight]}
                    >
                      {formData.content}
                    </ReactMarkdown>
                  ) : (
                    <div className="text-gray-400 dark:text-gray-500 text-sm">
                      输入内容后将在此处显示预览...
                    </div>
                  )}
                </div>
              </div>
            </div>
          )}

          {/* 查看模式:只显示预览 */}
          {!isEditing && (
            <div className="flex-1 prose prose-lg dark:prose-invert max-w-none overflow-auto">
              {formData.content ? (
                <ReactMarkdown
                  remarkPlugins={[remarkGfm]}
                  rehypePlugins={[rehypeHighlight]}
                >
                  {formData.content}
                </ReactMarkdown>
              ) : (
                <div className="text-gray-400 dark:text-gray-500 text-center py-16">
                  暂无内容，点击右上角"编辑"按钮添加内容
                </div>
              )}
            </div>
          )}
      </div>
    </div>
  );
}