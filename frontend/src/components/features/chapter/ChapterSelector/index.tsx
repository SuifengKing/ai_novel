import React from 'react';
import { ChevronLeft, ChevronRight } from 'lucide-react';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';

/**
 * 章节选择器组件
 */
interface ChapterSelectorProps {
  chapters: Array<{ id: number; title: string; chapter_number: number }>;
  currentChapterId: number;
  onSelectChapter: (chapterId: number) => void;
}

export const ChapterSelector: React.FC<ChapterSelectorProps> = ({
  chapters,
  currentChapterId,
  onSelectChapter,
}) => {
  const currentIndex = chapters.findIndex((ch) => ch.id === currentChapterId);
  const currentChapter = chapters[currentIndex];
  const prevChapter = currentIndex > 0 ? chapters[currentIndex - 1] : null;
  const nextChapter = currentIndex < chapters.length - 1 ? chapters[currentIndex + 1] : null;

  const handlePrevChapter = () => {
    if (prevChapter) {
      onSelectChapter(prevChapter.id);
    }
  };

  const handleNextChapter = () => {
    if (nextChapter) {
      onSelectChapter(nextChapter.id);
    }
  };

  if (chapters.length === 0) {
    return null;
  }

  return (
    <Card className="p-4">
      <div className="flex items-center justify-between gap-6">
        {/* 上一章 */}
        <Button
          variant="ghost"
          size="sm"
          icon={<ChevronLeft className="w-5 h-5" />}
          onClick={handlePrevChapter}
          disabled={!prevChapter}
        >
          上一章
        </Button>

        {/* 当前章节信息 */}
        <div className="flex flex-col items-center gap-1">
          <div className="text-xs text-gray-600 dark:text-gray-400">
            第 {currentChapter?.chapter_number || 0} 章
          </div>
          <div className="text-base font-semibold text-gray-900 dark:text-white">
            {currentChapter?.title || '未命名章节'}
          </div>
        </div>

        {/* 下一章 */}
        <Button
          variant="ghost"
          size="sm"
          icon={<ChevronRight className="w-5 h-5" />}
          onClick={handleNextChapter}
          disabled={!nextChapter}
        >
          下一章
        </Button>
      </div>

      {/* 章节进度 */}
      <div className="mt-4">
        <div className="flex items-center justify-between text-xs text-gray-600 dark:text-gray-400 mb-2">
          <span>章节进度</span>
          <span>
            {currentIndex + 1} / {chapters.length}
          </span>
        </div>
        <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2">
          <div
            className="bg-blue-500 h-2 rounded-full transition-all duration-300"
            style={{
              width: `${((currentIndex + 1) / chapters.length) * 100}%`,
            }}
          />
        </div>
      </div>
    </Card>
  );
};

export default ChapterSelector;