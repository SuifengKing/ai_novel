/* eslint-disable @typescript-eslint/no-unused-vars */
/* eslint-disable @typescript-eslint/no-explicit-any */
import React, { useState } from 'react';
import { useChapterStore } from '@/stores/chapterStore';
import Button from '@/components/common/Button';
import toast from '@/utils/toast';
import ChapterEditor from '@/components/features/chapter/ChapterEditor';
import ChapterSelector from '@/components/features/chapter/ChapterSelector';
import type { Chapter } from '@/types';

/**
 * 章节编辑器包装组件
 */
interface ChapterEditorWrapperProps {
  chapter: Chapter;
  detailedOutlines: any[];
  chapters: Chapter[];
  isNew: boolean;
  onUpdate: (data: any) => void;
  onBack: () => void;
  onSelectChapter: (id: number) => void;
}

export const ChapterEditorWrapper: React.FC<ChapterEditorWrapperProps> = ({
  chapter,
  detailedOutlines,
  chapters,
  isNew,
  onUpdate,
  onBack,
  onSelectChapter,
}) => {
  const [formData, setFormData] = useState({
    title: chapter.title,
    content: chapter.content,
    detailed_outline_id: chapter.detailed_outline_id,
  });

  const [isSaving, setIsSaving] = useState(false);

  // 处理内容变化
  const handleContentChange = (content: string) => {
    setFormData({ ...formData, content });
  };

  // 处理标题变化
  const handleTitleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setFormData({ ...formData, title: e.target.value });
  };

  // 处理细纲选择
  const handleDetailedOutlineChange = (e: React.ChangeEvent<HTMLSelectElement>) => {
    setFormData({
      ...formData,
      detailed_outline_id: e.target.value ? Number(e.target.value) : undefined,
    });
  };

  // 保存章节
  const handleSave = async () => {
    setIsSaving(true);
    try {
      await onUpdate({
        title: formData.title,
        content: formData.content,
        detailed_outline_id: formData.detailed_outline_id,
      });
      toast.success('保存成功');
    } catch (error) {
      toast.error('保存失败');
    } finally {
      setIsSaving(false);
    }
  };

  // 快捷键保存
  const handleQuickSave = () => {
    handleSave();
  };

  return (
    <div className="h-full flex flex-col bg-white dark:bg-gray-800 rounded-lg shadow-lg">
      {/* 头部 */}
      <div className="flex items-center gap-6 px-8 py-4 border-b border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 flex-shrink-0">
        <Button variant="text" onClick={onBack} className="text-gray-600 dark:text-gray-300 hover:text-gray-900 dark:hover:text-white flex-shrink-0">
          ← 返回列表
        </Button>
        
        {/* 居中的章节选择器 */}
        <div className="flex-1 flex justify-center">
          <ChapterSelector
            chapters={chapters}
            currentChapterId={chapter.id}
            onSelectChapter={onSelectChapter}
          />
        </div>

        <Button onClick={handleSave} disabled={isSaving} className="flex-shrink-0">
          {isSaving ? '保存中...' : (isNew ? '创建并保存' : '保存')}
        </Button>
      </div>

      {/* 章节信息 - 紧凑布局 */}
      <div className="px-8 py-4 border-b border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-900 flex-shrink-0">
        <div className="flex gap-4 items-start">
          <div className="flex-1">
            <label className="block text-sm font-semibold text-gray-700 dark:text-gray-300 mb-2">
              章节标题
            </label>
            <input
              type="text"
              className="w-full px-4 py-2 text-base font-medium border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white shadow-sm"
              value={formData.title}
              onChange={handleTitleChange}
              placeholder="请输入章节标题"
            />
          </div>
          <div className="w-64 flex-shrink-0">
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              关联细纲
            </label>
            <select
              className="w-full px-4 py-2 text-base border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white shadow-sm"
              value={formData.detailed_outline_id || ''}
              onChange={handleDetailedOutlineChange}
            >
              <option value="">选择细纲...</option>
              {detailedOutlines.map((outline) => (
                <option key={outline.id} value={outline.id}>
                  第 {outline.chapter_number} 章
                </option>
              ))}
            </select>
          </div>
        </div>
      </div>

      {/* 编辑器 */}
      <div className="flex-1 overflow-hidden min-h-[600px]">
        <ChapterEditor
          content={formData.content}
          onChange={handleContentChange}
          onSave={handleQuickSave}
          readonly={false}
        />
      </div>
    </div>
  );
};

export default ChapterEditorWrapper;