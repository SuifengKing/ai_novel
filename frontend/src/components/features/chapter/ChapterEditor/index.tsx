import React, { useEffect, useCallback } from 'react';
import { useEditor, EditorContent } from '@tiptap/react';
import StarterKit from '@tiptap/starter-kit';
import Underline from '@tiptap/extension-underline';
import Placeholder from '@tiptap/extension-placeholder';
import CharacterCount from '@tiptap/extension-character-count';
import Toolbar from '../Toolbar';
import './styles.css';

/**
 * 章节编辑器组件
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
  const [isFullscreen, setIsFullscreen] = React.useState(false);
  const [isDarkMode, setIsDarkMode] = React.useState(false);

  // 初始化编辑器
  const editor = useEditor({
    extensions: [
      StarterKit.configure({
        heading: {
          levels: [1, 2, 3],
        },
      }),
      Underline,
      Placeholder.configure({
        placeholder: '开始写作...',
      }),
      CharacterCount.configure({
        limit: null, // 不限制字数
      }),
    ],
    content,
    editable: !readonly,
    onUpdate: ({ editor }) => {
      onChange(editor.getHTML());
    },
    editorProps: {
      attributes: {
        class: `prose prose-sm sm:prose lg:prose-lg xl:prose-2xl mx-auto focus:outline-none ${
          isDarkMode ? 'dark' : ''
        }`,
      },
    },
  });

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

  if (!editor) {
    return null;
  }

  return (
    <div
      className={`chapter-editor-wrapper ${isFullscreen ? 'fullscreen' : ''} ${
        isDarkMode ? 'dark-mode' : ''
      }`}
    >
      <div className="chapter-editor">
        {/* 工具栏 */}
        {!readonly && (
          <Toolbar
            editor={editor}
            isFullscreen={isFullscreen}
            isDarkMode={isDarkMode}
            onToggleFullscreen={toggleFullscreen}
            onToggleDarkMode={toggleDarkMode}
          />
        )}

        {/* 编辑器内容区 */}
        <div className="editor-content">
          <EditorContent editor={editor} />
        </div>

        {/* 底部状态栏 */}
        <div className="editor-footer">
          <div className="flex items-center gap-4 text-sm text-gray-500 dark:text-gray-400">
            <span>字数: {editor.storage.characterCount.characters()}</span>
            <span>字符数: {editor.storage.characterCount.words()}</span>
          </div>
          <div className="text-xs text-gray-400 dark:text-gray-500">
            {readonly ? '只读模式' : 'Ctrl+S 保存 | Esc 退出全屏'}
          </div>
        </div>
      </div>
    </div>
  );
};

export default ChapterEditor;