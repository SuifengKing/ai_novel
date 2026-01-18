/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState } from 'react';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';
import Loading from '@/components/common/Loading';
import toast from '@/utils/toast';
import aiService from '@/services/aiService';

/**
 * 灵感生成器页面
 */
export default function Inspiration() {
  const [keywords, setKeywords] = useState<string[]>([]);
  const [currentKeyword, setCurrentKeyword] = useState('');
  const [count, setCount] = useState(5);
  const [style, setStyle] = useState('创意');
  const [isLoading, setIsLoading] = useState(false);
  const [results, setResults] = useState<any[]>([]);
  const [savedResults, setSavedResults] = useState<any[]>([]);

  const styles = ['创意', '悬疑', '浪漫', '科幻', '奇幻', '现实', '历史'];

  const addKeyword = () => {
    if (currentKeyword.trim() && !keywords.includes(currentKeyword.trim())) {
      setKeywords([...keywords, currentKeyword.trim()]);
      setCurrentKeyword('');
    }
  };

  const removeKeyword = (keyword: string) => {
    setKeywords(keywords.filter((k) => k !== keyword));
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter') {
      addKeyword();
    }
  };

  const generateInspiration = async () => {
    if (keywords.length === 0) {
      toast.error('请至少输入一个关键词');
      return;
    }

    setIsLoading(true);
    try {
      const response = await aiService.generateInspiration({
        keywords,
        count,
        style,
      });
      setResults(response.items);
      toast.success('生成成功');
    } catch {
      toast.error('生成失败');
    } finally {
      setIsLoading(false);
    }
  };

  const saveResult = (result: any) => {
    if (!savedResults.find((r) => r.title === result.title)) {
      setSavedResults([...savedResults, result]);
      toast.success('已收藏');
    } else {
      toast.warning('已收藏');
    }
  };

  const removeSavedResult = (title: string) => {
    setSavedResults(savedResults.filter((r) => r.title !== title));
    toast.success('已移除');
  };

  return (
    <div className="h-full flex flex-col p-6">
      <h1 className="text-2xl font-bold text-gray-900 dark:text-white mb-6">灵感生成器</h1>

      <div className="flex gap-6 flex-1 overflow-auto">
        {/* 左侧：输入区域 */}
        <div className="w-96 flex flex-col gap-4">
          <Card className="p-4">
            <h2 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">关键词</h2>
            <div className="flex gap-2 mb-4">
              <input
                type="text"
                className="flex-1 px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white"
                value={currentKeyword}
                onChange={(e) => setCurrentKeyword(e.target.value)}
                onKeyPress={handleKeyPress}
                placeholder="输入关键词..."
              />
              <Button onClick={addKeyword}>添加</Button>
            </div>
            <div className="flex flex-wrap gap-2">
              {keywords.map((keyword) => (
                <span
                  key={keyword}
                  className="inline-flex items-center px-3 py-1 bg-blue-100 text-blue-800 rounded-full text-sm"
                >
                  {keyword}
                  <button
                    className="ml-2 hover:text-blue-600"
                    onClick={() => removeKeyword(keyword)}
                  >
                    ×
                  </button>
                </span>
              ))}
            </div>
          </Card>

          <Card className="p-4">
            <h2 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">生成设置</h2>
            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                  生成数量
                </label>
                <input
                  type="number"
                  min="1"
                  max="10"
                  className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white"
                  value={count}
                  onChange={(e) => setCount(Number(e.target.value))}
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                  风格
                </label>
                <select
                  className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white"
                  value={style}
                  onChange={(e) => setStyle(e.target.value)}
                >
                  {styles.map((s) => (
                    <option key={s} value={s}>
                      {s}
                    </option>
                  ))}
                </select>
              </div>
            </div>
            <Button onClick={generateInspiration} disabled={isLoading} className="w-full mt-4">
              {isLoading ? <Loading /> : '生成灵感'}
            </Button>
          </Card>

          <Card className="p-4 flex-1">
            <h2 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">已收藏</h2>
            <div className="space-y-2 overflow-auto max-h-64">
              {savedResults.map((result, index) => (
                <div key={index} className="p-3 bg-gray-50 dark:bg-gray-800 rounded-lg">
                  <div className="flex justify-between items-start">
                    <div className="flex-1">
                      <p className="font-medium text-gray-900 dark:text-white">{result.title}</p>
                      <p className="text-sm text-gray-600 dark:text-gray-400 mt-1">
                        {result.content.substring(0, 50)}...
                      </p>
                    </div>
                    <Button
                      variant="danger"
                      size="sm"
                      onClick={() => removeSavedResult(result.title)}
                    >
                      移除
                    </Button>
                  </div>
                </div>
              ))}
              {savedResults.length === 0 && (
                <p className="text-sm text-gray-500 dark:text-gray-400 text-center">
                  暂无收藏的灵感
                </p>
              )}
            </div>
          </Card>
        </div>

        {/* 右侧：结果区域 */}
        <div className="flex-1">
          <h2 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">生成结果</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {results.map((result, index) => (
              <Card key={index} className="p-4">
                <div className="flex justify-between items-start mb-2">
                  <h3 className="text-lg font-semibold text-gray-900 dark:text-white">
                    {result.title}
                  </h3>
                  <Button size="sm" onClick={() => saveResult(result)}>
                    收藏
                  </Button>
                </div>
                <p className="text-gray-600 dark:text-gray-400 mb-3">{result.content}</p>
                <div className="flex flex-wrap gap-2">
                  {result.tags?.map((tag: string, tagIndex: number) => (
                    <span
                      key={tagIndex}
                      className="inline-block px-2 py-1 text-xs bg-gray-100 dark:bg-gray-700 text-gray-600 dark:text-gray-300 rounded"
                    >
                      {tag}
                    </span>
                  ))}
                </div>
              </Card>
            ))}
          </div>
          {results.length === 0 && !isLoading && (
            <div className="text-center py-12 text-gray-500 dark:text-gray-400">
              输入关键词并点击生成按钮开始
            </div>
          )}
        </div>
      </div>
    </div>
  );
}