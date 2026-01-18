import React from 'react';
import { FileText, Clock } from 'lucide-react';
import Card from '@/components/common/Card';

/**
 * 字数统计组件
 */
interface WordCountProps {
  wordCount: number;
  characterCount: number;
  writingTime?: number; // 写作时间（分钟）
}

export const WordCount: React.FC<WordCountProps> = ({
  wordCount,
  characterCount,
  writingTime,
}) => {
  // 计算阅读时间（假设每分钟阅读300字）
  const readingTime = Math.ceil(wordCount / 300);

  return (
    <Card className="p-4">
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {/* 字数 */}
        <div className="flex items-center gap-2">
          <FileText className="w-5 h-5 text-blue-500" />
          <div>
            <div className="text-sm text-gray-600 dark:text-gray-400">字数</div>
            <div className="text-lg font-semibold text-gray-900 dark:text-white">
              {wordCount.toLocaleString()}
            </div>
          </div>
        </div>

        {/* 字符数 */}
        <div className="flex items-center gap-2">
          <FileText className="w-5 h-5 text-green-500" />
          <div>
            <div className="text-sm text-gray-600 dark:text-gray-400">字符数</div>
            <div className="text-lg font-semibold text-gray-900 dark:text-white">
              {characterCount.toLocaleString()}
            </div>
          </div>
        </div>

        {/* 阅读时间 */}
        <div className="flex items-center gap-2">
          <Clock className="w-5 h-5 text-purple-500" />
          <div>
            <div className="text-sm text-gray-600 dark:text-gray-400">阅读时间</div>
            <div className="text-lg font-semibold text-gray-900 dark:text-white">
              {readingTime}分钟
            </div>
          </div>
        </div>

        {/* 写作时间 */}
        {writingTime !== undefined && (
          <div className="flex items-center gap-2">
            <Clock className="w-5 h-5 text-orange-500" />
            <div>
              <div className="text-sm text-gray-600 dark:text-gray-400">写作时间</div>
              <div className="text-lg font-semibold text-gray-900 dark:text-white">
                {writingTime}分钟
              </div>
            </div>
          </div>
        )}
      </div>
    </Card>
  );
};

export default WordCount;