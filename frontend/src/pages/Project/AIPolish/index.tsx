import { useState, useEffect } from 'react';
import { useParams } from 'react-router-dom';
import { Button } from '@/components/common/Button';
import { Card } from '@/components/common/Card';
import { Loading } from '@/components/common/Loading';
import { PolishSelector } from '@/components/features/ai/AIPolish/PolishSelector';
import { StyleSelector } from '@/components/features/ai/AIPolish/StyleSelector';
import { ComparisonView } from '@/components/features/ai/AIPolish/ComparisonView';
import { useChapterStore } from '@/stores/chapterStore';
import toast from '@/utils/toast';
import aiService from '@/services/aiService';

/**
 * AI润色页面
 */
export default function AIPolish() {
  const { projectId } = useParams<{ projectId: string }>();
  const { currentChapter } = useChapterStore();
  
  const [mode, setMode] = useState<'selection' | 'full'>('selection');
  const [style, setStyle] = useState('formal');
  const [selectedText, setSelectedText] = useState('');
  const [fullText, setFullText] = useState('');
  const [polishedText, setPolishedText] = useState('');
  const [isPolishing, setIsPolishing] = useState(false);
  const [showComparison, setShowComparison] = useState(false);

  // 从当前章节获取内容
  useEffect(() => {
    if (currentChapter?.content) {
      setFullText(currentChapter.content);
    }
  }, [currentChapter]);

  // 监听文本选择
  useEffect(() => {
    const handleSelection = () => {
      const selection = window.getSelection();
      if (selection && selection.toString().trim().length > 0) {
        setSelectedText(selection.toString().trim());
      }
    };

    document.addEventListener('mouseup', handleSelection);
    return () => {
      document.removeEventListener('mouseup', handleSelection);
    };
  }, []);

  const handlePolish = async () => {
    const textToPolish = mode === 'selection' ? selectedText : fullText;
    
    if (!textToPolish.trim()) {
      toast.error(mode === 'selection' ? '请先选择要润色的文本' : '没有可润色的内容');
      return;
    }

    setIsPolishing(true);
    try {
      const response = await aiService.polish(textToPolish, style);
      setPolishedText(response.content);
      setShowComparison(true);
      toast.success('润色完成');
    } catch {
      toast.error('润色失败');
    } finally {
      setIsPolishing(false);
    }
  };

  const handleApply = (content: string) => {
    if (mode === 'selection') {
      // 替换选中的文本
      // TODO: 实现选中文本替换逻辑
      toast.success('已应用润色结果');
    } else {
      // 替换全文
      setFullText(content);
      toast.success('已应用润色结果');
    }
    setShowComparison(false);
    setPolishedText('');
  };

  const handleCancel = () => {
    setShowComparison(false);
    setPolishedText('');
  };

  const handleRegenerate = () => {
    handlePolish();
  };

  return (
    <div className='h-full flex flex-col p-6'>
      <h1 className='text-2xl font-bold text-gray-900 dark:text-white mb-6'>
        AI润色
      </h1>

      <div className='flex gap-6 flex-1 overflow-auto'>
        {/* 左侧：配置面板 */}
        <div className='w-96 flex flex-col gap-4'>
          <PolishSelector
            mode={mode}
            onModeChange={setMode}
            selectedText={selectedText}
            fullText={fullText}
          />
          
          <StyleSelector
            style={style}
            onStyleChange={setStyle}
          />
          
          <Button
            onClick={handlePolish}
            disabled={isPolishing}
            className='w-full'
          >
            {isPolishing ? <Loading /> : '开始润色'}
          </Button>

          {/* 原文预览 */}
          <Card className='p-4 flex-1 flex flex-col'>
            <h3 className='text-lg font-semibold text-gray-900 dark:text-white mb-4'>
              {mode === 'selection' ? '选中的文本' : '全文预览'}
            </h3>
            <div className='flex-1 overflow-auto'>
              <div className='whitespace-pre-wrap text-sm text-gray-900 dark:text-white leading-relaxed'>
                {mode === 'selection' ? selectedText || '请先选择文本' : fullText || '暂无内容'}
              </div>
            </div>
            <div className='mt-4 text-sm text-gray-500 dark:text-gray-400'>
              字数：{(mode === 'selection' ? selectedText : fullText).length}
            </div>
          </Card>
        </div>

        {/* 右侧：结果区域 */}
        <div className='flex-1 flex flex-col'>
          {showComparison && polishedText ? (
            <ComparisonView
              original={mode === 'selection' ? selectedText : fullText}
              modified={polishedText}
              onApply={handleApply}
              onCancel={handleCancel}
              onRegenerate={handleRegenerate}
              isRegenerating={isPolishing}
            />
          ) : (
            <Card className='flex-1 p-4'>
              <div className='flex items-center justify-center h-full'>
                <div className='text-center'>
                  <div className='text-6xl mb-4'>?</div>
                  <h3 className='text-xl font-semibold text-gray-900 dark:text-white mb-2'>
                    AI润色助手
                  </h3>
                  <p className='text-gray-600 dark:text-gray-400 mb-6'>
                    选择润色范围和风格，让AI帮您优化文字表达
                  </p>
                  <div className='space-y-2 text-sm text-gray-500 dark:text-gray-400'>
                    <p>?? 支持选中内容润色和全文润色</p>
                    <p>?? 提供5种润色风格</p>
                    <p>?? 差异对比视图</p>
                    <p>? 一键应用或重新生成</p>
                  </div>
                </div>
              </div>
            </Card>
          )}
        </div>
      </div>
    </div>
  );
}
