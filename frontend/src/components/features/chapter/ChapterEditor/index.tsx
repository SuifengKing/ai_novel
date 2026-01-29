import React, { useEffect, useCallback, useState } from 'react';
import Button from '@/components/common/Button';
import './styles.css';

/**
 * 章节编辑器组件 - 纯文本模式
 */
interface ChapterEditorProps {
  content: string;
  onChange: (content: string) => void;
  onSave?: () => void;
  readonly?: boolean;
}

export const ChapterEditor: React.FC<ChapterEditorProps> = ({
  content,
  onChange,
  onSave,
  readonly = false,
}) => {
  const [isFullscreen, setIsFullscreen] = useState(false);
  const [isDarkMode, setIsDarkMode] = useState(false);
  const [textContent, setTextContent] = useState(content);

  // 同步外部内容
  useEffect(() => {
    setTextContent(content);
  }, [content]);

  // 计算字数统计
  const calculateStats = (text: string) => {
    const chars = text.length;
    const chinese = (text.match(/[\u4e00-\u9fa5\u3000-\u303f\uff00-\uffef]/g) || []).length;
    const english = (text.match(/[a-zA-Z]+/g) || []).length;
    const paragraphs = text.split('\n').filter(p => p.trim()).length;
    const lines = text.split('\n').length;

    return { chars, chinese, english, paragraphs, lines };
  };

  const stats = calculateStats(textContent);

  // 处理内容变化
  const handleChange = (e: React.ChangeEvent<HTMLTextAreaElement>) => {
    const newContent = e.target.value;
    setTextContent(newContent);
    onChange(newContent);
  };

  // 处理快捷键
  const handleKeyDown = useCallback(
    (e: KeyboardEvent) => {
      // Ctrl+S 或 Cmd+S 保存
      if ((e.ctrlKey || e.metaKey) && e.key === 's') {
        e.preventDefault();
        onSave?.();
      }

      // Esc 退出全屏
      if (e.key === 'Escape' && isFullscreen) {
        setIsFullscreen(false);
      }
    },
    [isFullscreen, onSave]
  );

  // 注册快捷键监听
  useEffect(() => {
    window.addEventListener('keydown', handleKeyDown);
    return () => {
      window.removeEventListener('keydown', handleKeyDown);
    };
  }, [handleKeyDown]);

  // 处理全屏切换
  const toggleFullscreen = () => {
    setIsFullscreen(!isFullscreen);
  };

  // 处理暗色模式切换
  const toggleDarkMode = () => {
    setIsDarkMode(!isDarkMode);
  };

  return (
    <div
      className={`chapter-editor-wrapper ${isFullscreen ? 'fullscreen' : ''} ${
        isDarkMode ? 'dark-mode' : ''
      }`}
    >
      <div className="chapter-editor">
        {/* 工具栏 */}
        {!readonly && (
          <div className="editor-toolbar">
            <div className="toolbar-left">
              <Button
                variant="ghost"
                size="sm"
                onClick={toggleDarkMode}
                title={isDarkMode ? '切换到明亮模式' : '切换到暗色模式'}
              >
                {isDarkMode ? '☀️' : '🌙'}
              </Button>
              <Button
                variant="ghost"
                size="sm"
                onClick={toggleFullscreen}
                title={isFullscreen ? '退出全屏' : '全屏模式'}
              >
                {isFullscreen ? '⛶' : '⛶'}
              </Button>
            </div>
            <div className="toolbar-right">
              <span className="text-xs text-gray-500 dark:text-gray-400">
                Ctrl+S 保存 | Esc 退出全屏
              </span>
            </div>
          </div>
        )}

        {/* 写作区域 */}
        <div className="writing-area-container">
          <textarea
            className="writing-area"
            value={textContent}
            onChange={handleChange}
            readOnly={readonly}
            placeholder="开始写作..."
            disabled={readonly}
          />
        </div>

        {/* 底部状态栏 */}
        <div className="editor-footer">
          <div className="flex items-center gap-6 text-sm text-gray-500 dark:text-gray-400">
            <span>总字数: <strong>{stats.chars}</strong></span>
            <span>中文: <strong>{stats.chinese}</strong></span>
            <span>英文: <strong>{stats.english}</strong></span>
            <span>段落: <strong>{stats.paragraphs}</strong></span>
            <span>行数: <strong>{stats.lines}</strong></span>
          </div>
          <div className="text-xs text-gray-400 dark:text-gray-500">
            {readonly ? '只读模式' : '纯文本模式'}
          </div>
        </div>
      </div>
    </div>
  );
};

export default ChapterEditor;