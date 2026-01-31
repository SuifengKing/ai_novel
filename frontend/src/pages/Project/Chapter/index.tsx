/* eslint-disable @typescript-eslint/no-unused-vars */
/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useChapterStore } from '@/stores/chapterStore';
import { useDetailedOutlineStore } from '@/stores/detailedOutlineStore';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';
import Loading from '@/components/common/Loading';
import { formatDate } from '@/utils/date';
import toast from '@/utils/toast';
import ChapterEditorWrapper from '@/components/features/chapter/ChapterEditorWrapper';


/**
 * 章节管理页面
 */
export default function Chapter() {
  const { projectId } = useParams<{ projectId: string }>();
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState<'list' | 'editor'>('list');

  const {
    chapters,
    currentChapter,
    loading,
    error,
    fetchChapters,
    fetchChapter,
    createChapter,
    updateChapter,
    deleteChapter,
    setCurrentChapter,
  } = useChapterStore();

  const { detailedOutlines, fetchDetailedOutlines } = useDetailedOutlineStore();

  // 加载章节列表和细纲列表
  useEffect(() => {
    if (projectId) {
      fetchChapters(Number(projectId));
      fetchDetailedOutlines(Number(projectId));
    }
  }, [projectId, fetchChapters, fetchDetailedOutlines]);

  // 显示错误
  useEffect(() => {
    if (error) {
      toast.error(error);
    }
  }, [error]);

  // 选择章节
  const handleSelect = async (id: number) => {
    try {
      await fetchChapter(id);
      setActiveTab('editor');
    } catch (error) {
      toast.error('加载章节失败');
    }
  };

  // 创建新章节
  const handleCreate = () => {
    if (!projectId) return;

    // 创建一个临时的本地章节对象，不调用API
    const tempChapter = {
      id: Date.now(), // 使用时间戳作为临时ID
      project_id: Number(projectId),
      outline_id: undefined,
      detailed_outline_id: undefined,
      chapter_number: chapters.length + 1,
      title: `第 ${chapters.length + 1} 章`,
      content: '',
      created_at: new Date().toISOString(),
      updated_at: new Date().toISOString(),
    };

    setCurrentChapter(tempChapter);
    setActiveTab('editor');
  };

  // 删除章节
  const handleDelete = async (id: number) => {
    try {
      await deleteChapter(id);
      toast.success('删除成功');
    } catch (error) {
      toast.error('删除失败');
    }
  };

  // AI生成章节
  const handleAIGenerate = () => {
    if (!projectId) return;
    navigate(`/project/${projectId}/generate/chapter`);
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
            <span className="text-2xl">📖</span>
          </div>
          <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-400 dark:to-purple-400 bg-clip-text text-transparent">
            章节管理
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
            新建章节
          </Button>
        </div>
      </div>

{/* 内容区域 */}
      <div className="flex-1 overflow-auto p-6">
        {activeTab === 'list' && (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {chapters.map((chapter) => (
              <Card
                key={chapter.id}
                className="group cursor-pointer bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-lg hover:shadow-2xl hover:shadow-blue-500/25 transition-all duration-300 transform hover:-translate-y-1 hover:scale-[1.02]"
                onClick={() => handleSelect(chapter.id)}
              >
                <div className="p-6">
                  <div className="flex justify-between items-start mb-4">
                    <div className="flex-1 min-w-0">
                      <div className="flex items-center gap-3 mb-3">
                        <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg shadow-md group-hover:shadow-lg transition-shadow flex-shrink-0">
                          <span className="text-2xl">📖</span>
                        </div>
                        <h3 className="text-lg font-bold text-gray-900 dark:text-white truncate flex-1">
                          {chapter.title || `第${chapter.chapter_number}章`}
                        </h3>
                      </div>
                      <span className="inline-flex items-center gap-1.5 px-3 py-1 text-xs font-semibold text-white bg-gradient-to-r from-blue-500 to-cyan-500 rounded-full shadow-md">
                        第{chapter.chapter_number}章
                      </span>
                    </div>
                    <Button
                      variant="danger"
                      size="sm"
                      onClick={(e) => {
                        e.stopPropagation();
                        handleDelete(chapter.id);
                      }}
                    >
                      删除
                    </Button>
                  </div>
                  {chapter.content && (
                    <div className="p-3 bg-gradient-to-br from-blue-50 to-purple-50 dark:from-blue-900/20 dark:to-purple-900/20 rounded-lg mb-3">
                      <p className="text-sm text-gray-700 dark:text-gray-300 line-clamp-3">
                        {chapter.content}
                      </p>
                    </div>
                  )}
                  <div className="mt-4 pt-4 border-t border-gray-200/50 dark:border-gray-700/50">
                    <p className="text-xs text-gray-500 dark:text-gray-400">
                      创建时间：{formatDate(chapter.created_at)}
                    </p>
                  </div>
                </div>
              </Card>
            ))}
            {chapters.length === 0 && (
              <div className="col-span-full text-center py-20 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm rounded-xl border-2 border-dashed border-gray-200/50 dark:border-gray-700/50">
                <div className="relative inline-block mb-6">
                  <div className="absolute inset-0 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full blur-2xl opacity-20 animate-pulse"></div>
                  <div className="relative bg-gradient-to-br from-blue-100 to-purple-100 dark:from-blue-900/30 dark:to-purple-900/30 rounded-full p-8">
                    <span className="text-6xl">📖</span>
                  </div>
                </div>
                <p className="text-gray-500 dark:text-gray-400 mb-2 text-lg">
                  暂无章节
                </p>
                <p className="text-sm text-gray-400 dark:text-gray-500">
                  点击上方按钮创建第一个章节
                </p>
              </div>
            )}
          </div>
        )}

        {activeTab === 'editor' && currentChapter && (
          <ChapterEditorWrapper
            chapter={currentChapter}
            detailedOutlines={detailedOutlines}
            chapters={chapters}
            isNew={!chapters.find(c => c.id === currentChapter.id)}
            onUpdate={async (data) => {
              try {
                // 如果是新建的章节（临时ID），先调用创建API
                if (!chapters.find(c => c.id === currentChapter.id)) {
                  const newChapter = await createChapter(Number(projectId), {
                    ...data,
                    chapter_number: currentChapter.chapter_number,
                  });
                  setCurrentChapter(newChapter);
                } else {
                  // 否则调用更新API
                  await updateChapter(currentChapter.id, data);
                }
                toast.success('保存成功');
                // 保存成功后自动返回列表
                setActiveTab('list');
                setCurrentChapter(null);
                // 重新加载列表以获取最新数据
                fetchChapters(Number(projectId));
              } catch (error) {
                toast.error('保存失败');
              }
            }}
            onBack={() => {
              setActiveTab('list');
              setCurrentChapter(null);
            }}
            onSelectChapter={handleSelect}
          />
        )}
      </div>
    </div>
  );
}