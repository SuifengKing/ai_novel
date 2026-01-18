import { useState } from 'react';
import { useParams } from 'react-router-dom';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';
import Loading from '@/components/common/Loading';
import toast from '@/utils/toast';
import aiService from '@/services/aiService';

/**
 * AI内容生成器页面
 */
export default function AIGenerator() {
  const { projectId } = useParams<{ projectId: string }>();
  const [contentType, setContentType] = useState('worldview');
  const [isLoading, setIsLoading] = useState(false);
  const [generatedContent, setGeneratedContent] = useState('');
  const [isStreaming, setIsStreaming] = useState(false);
  const [length, setLength] = useState(500);
  const [style, setStyle] = useState('详细');
  const [temperature, setTemperature] = useState(0.7);

  const contentTypes = [
    { value: 'worldview', label: '世界观' },
    { value: 'character', label: '角色' },
    { value: 'scene', label: '场景' },
    { value: 'outline', label: '大纲' },
    { value: 'detailed-outline', label: '细纲' },
    { value: 'chapter', label: '章节' },
  ];

  const styles = ['简洁', '详细', '生动', '正式', '随意'];

  const generateContent = async () => {
    if (!projectId) return;

    setIsLoading(true);
    setIsStreaming(true);
    setGeneratedContent('');

    try {
      const params = {
        reference_ids: [],
        length,
        style,
        temperature,
      };

      if (contentType === 'chapter') {
        // 章节使用流式输出
        await aiService.generateChapter(
          Number(projectId),
          params,
          (chunk) => {
            setGeneratedContent((prev) => prev + chunk);
          },
          () => {
            setIsLoading(false);
            setIsStreaming(false);
            toast.success('生成完成');
          },
          () => {
            toast.error('生成失败');
            setIsLoading(false);
            setIsStreaming(false);
          }
        );
      } else {
        // 其他类型使用普通输出
        let response;
        switch (contentType) {
          case 'worldview':
            response = await aiService.generateWorldview(Number(projectId), params);
            break;
          case 'character':
            response = await aiService.generateCharacter(Number(projectId), params);
            break;
          case 'scene':
            response = await aiService.generateScene(Number(projectId), params);
            break;
          case 'outline':
            response = await aiService.generateOutline(Number(projectId), params);
            break;
          case 'detailed-outline':
            response = await aiService.generateDetailedOutline(Number(projectId), params);
            break;
          default:
            throw new Error('未知的内容类型');
        }
        setGeneratedContent(response.content);
        setIsLoading(false);
        setIsStreaming(false);
        toast.success('生成完成');
      }
    } catch {
      toast.error('生成失败');
      setIsLoading(false);
      setIsStreaming(false);
    }
  };

  const copyContent = () => {
    navigator.clipboard.writeText(generatedContent);
    toast.success('已复制到剪贴板');
  };

  return (
    <div className="h-full flex flex-col p-6">
      <h1 className="text-2xl font-bold text-gray-900 dark:text-white mb-6">AI内容生成器</h1>

      <div className="flex gap-6 flex-1 overflow-auto">
        {/* 左侧：配置区域 */}
        <div className="w-96 flex flex-col gap-4">
          <Card className="p-4">
            <h2 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">内容类型</h2>
            <div className="space-y-2">
              {contentTypes.map((type) => (
                <button
                  key={type.value}
                  className={`w-full px-4 py-2 rounded-lg text-left transition-colors ${
                    contentType === type.value
                      ? 'bg-blue-500 text-white'
                      : 'bg-gray-100 dark:bg-gray-800 text-gray-900 dark:text-white hover:bg-gray-200 dark:hover:bg-gray-700'
                  }`}
                  onClick={() => setContentType(type.value)}
                >
                  {type.label}
                </button>
              ))}
            </div>
          </Card>

          <Card className="p-4">
            <h2 className="text-lg font-semibold text-gray-900 dark:text-white mb-4">生成参数</h2>
            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                  字数限制
                </label>
                <input
                  type="number"
                  min="100"
                  max="5000"
                  step="100"
                  className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white"
                  value={length}
                  onChange={(e) => setLength(Number(e.target.value))}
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
              <div>
                <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                  创造性温度: {temperature}
                </label>
                <input
                  type="range"
                  min="0"
                  max="1"
                  step="0.1"
                  className="w-full"
                  value={temperature}
                  onChange={(e) => setTemperature(Number(e.target.value))}
                />
                <div className="flex justify-between text-xs text-gray-500 dark:text-gray-400 mt-1">
                  <span>保守</span>
                  <span>创新</span>
                </div>
              </div>
            </div>
          </Card>

          <Button onClick={generateContent} disabled={isLoading} className="w-full">
            {isLoading ? <Loading /> : '生成内容'}
          </Button>
        </div>

        {/* 右侧：结果区域 */}
        <div className="flex-1 flex flex-col">
          <div className="flex justify-between items-center mb-4">
            <h2 className="text-lg font-semibold text-gray-900 dark:text-white">生成结果</h2>
            {generatedContent && (
              <div className="flex gap-2">
                <Button variant="secondary" size="sm" onClick={copyContent}>
                  复制
                </Button>
                <Button variant="primary" size="sm">
                  保存到项目
                </Button>
              </div>
            )}
          </div>
          <Card className="flex-1 p-4 overflow-auto">
            {isStreaming ? (
              <div className="flex items-center justify-center h-full">
                <div className="text-center">
                  <Loading />
                  <p className="mt-4 text-gray-500 dark:text-gray-400">
                    正在生成中...
                  </p>
                </div>
              </div>
            ) : generatedContent ? (
              <div className="whitespace-pre-wrap text-gray-900 dark:text-white leading-relaxed">
                {generatedContent}
              </div>
            ) : (
              <div className="flex items-center justify-center h-full">
                <p className="text-gray-500 dark:text-gray-400">
                  选择内容类型和参数后点击生成按钮
                </p>
              </div>
            )}
          </Card>
        </div>
      </div>
    </div>
  );
}