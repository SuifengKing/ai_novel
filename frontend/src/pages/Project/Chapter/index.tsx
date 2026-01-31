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
    <div className="h-full flex flex-col">
      {/* 头部操作栏 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800">
        <h1 className="text-2xl font-bold text-gray-900 dark:text-white">章节管理</h1>
        <div className="flex gap-2">
          <Button variant="secondary" onClick={handleAIGenerate}>
            🤖 AI生成
          </Button>
          <Button onClick={handleCreate}>新建章节</Button>
        </div>
      </div>

      {/* 内容区域 */}
      <div className="flex-1 overflow-auto p-6 bg-gray-50 dark:bg-gray-900">
        {activeTab === 'list' && (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {chapters.map((chapter) => (
              <Card
                key={chapter.id}
                className="cursor-pointer hover:shadow-xl hover:border-blue-400 transition-all duration-300 transform hover:-translate-y-1"
                onClick={() => handleSelect(chapter.id)}
              >
                <div className="p-6">
                  <div className="flex justify-between items-start mb-4">
                    <div className="flex-1">
                      <div className="flex items-center gap-2 mb-2">
                        <span className="text-2xl">📖</span>
                        <h3 className="text-lg font-semibold text-gray-900 dark:text-white">
                          {chapter.title}
                        </h3>
                      </div>
                      <span className="inline-block px-2 py-1 text-xs font-medium bg-gray-100 text-gray-800 rounded dark:bg-gray-700 dark:text-gray-300">
                        第 {chapter.chapter_number} 章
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
                  <div>
                    <p className="text-sm text-gray-600 dark:text-gray-300 line-clamp-2 mb-2">
                      {chapter.content || '暂无内容'}
                    </p>
                  </div>
                  <div className="mt-4 pt-4 border-t border-gray-200 dark:border-gray-700">
                    <p className="text-xs text-gray-500 dark:text-gray-400">
                      字数：{chapter.content?.length || 0} | 创建时间：{formatDate(chapter.created_at)}
                    </p>
                  </div>
                </div>
              </Card>
            ))}
            {chapters.length === 0 && (
              <div className="col-span-full text-center py-16 bg-white dark:bg-gray-800 rounded-lg border-2 border-dashed border-gray-300 dark:border-gray-600">
                <div className="text-6xl mb-4">📖</div>
                <p className="text-gray-500 dark:text-gray-400 mb-2">暂无章节</p>
                <p className="text-sm text-gray-400 dark:text-gray-500">点击上方按钮创建第一个章节</p>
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