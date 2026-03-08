/* eslint-disable @typescript-eslint/no-explicit-any */
import React from 'react';
import { Editor } from '@tiptap/react';
import {
  Bold,
  Italic,
  Underline,
  Strikethrough,
  List,
  ListOrdered,
  Heading1,
  Heading2,
  Heading3,
  Quote,
  Code,
  Link,
  Undo,
  Redo,
  Maximize2,
  Minimize2,
  Moon,
  Sun,
} from 'lucide-react';
import Button from '@/components/common/Button';

/**
 * 工具栏组件
 */
interface ToolbarProps {
  editor: Editor | null;
  isFullscreen: boolean;
  isDarkMode: boolean;
  onToggleFullscreen: () => void;
  onToggleDarkMode: () => void;
}

export const Toolbar: React.FC<ToolbarProps> = ({
  editor,
  isFullscreen,
  isDarkMode,
  onToggleFullscreen,
  onToggleDarkMode,
}) => {
  if (!editor) {
    return null;
  }

  const buttons = [
    // 撤销/重做
    {
      group: 'history',
      items: [
        {
          icon: <Undo className="w-4 h-4" />,
          title: '撤销 (Ctrl+Z)',
          onClick: () => (editor as any).chain().focus().undo().run(),
          disabled: !(editor as any).can().undo(),
        },
        {
          icon: <Redo className="w-4 h-4" />,
          title: '重做 (Ctrl+Y)',
          onClick: () => (editor as any).chain().focus().redo().run(),
          disabled: !(editor as any).can().redo(),
        },
      ],
    },
    // 标题
    {
      group: 'heading',
      items: [
        {
          icon: <Heading1 className="w-4 h-4" />,
          title: '标题1',
          onClick: () => (editor as any).chain().focus().toggleHeading({ level: 1 }).run(),
          isActive: () => (editor as any).isActive('heading', { level: 1 }),
        },
        {
          icon: <Heading2 className="w-4 h-4" />,
          title: '标题2',
          onClick: () => (editor as any).chain().focus().toggleHeading({ level: 2 }).run(),
          isActive: () => (editor as any).isActive('heading', { level: 2 }),
        },
        {
          icon: <Heading3 className="w-4 h-4" />,
          title: '标题3',
          onClick: () => (editor as any).chain().focus().toggleHeading({ level: 3 }).run(),
          isActive: () => (editor as any).isActive('heading', { level: 3 }),
        },
      ],
    },
    // 文本格式
    {
      group: 'format',
      items: [
        {
          icon: <Bold className="w-4 h-4" />,
          title: '加粗 (Ctrl+B)',
          onClick: () => (editor as any).chain().focus().toggleBold().run(),
          isActive: () => (editor as any).isActive('bold'),
        },
        {
          icon: <Italic className="w-4 h-4" />,
          title: '斜体 (Ctrl+I)',
          onClick: () => (editor as any).chain().focus().toggleItalic().run(),
          isActive: () => (editor as any).isActive('italic'),
        },
        {
          icon: <Underline className="w-4 h-4" />,
          title: '下划线 (Ctrl+U)',
          onClick: () => (editor as any).chain().focus().toggleUnderline().run(),
          isActive: () => (editor as any).isActive('underline'),
        },
        {
          icon: <Strikethrough className="w-4 h-4" />,
          title: '删除线',
          onClick: () => (editor as any).chain().focus().toggleStrike().run(),
          isActive: () => (editor as any).isActive('strike'),
        },
      ],
    },
    // 列表
    {
      group: 'list',
      items: [
        {
          icon: <List className="w-4 h-4" />,
          title: '无序列表',
          onClick: () => (editor as any).chain().focus().toggleBulletList().run(),
          isActive: () => (editor as any).isActive('bulletList'),
        },
        {
          icon: <ListOrdered className="w-4 h-4" />,
          title: '有序列表',
          onClick: () => (editor as any).chain().focus().toggleOrderedList().run(),
          isActive: () => (editor as any).isActive('orderedList'),
        },
      ],
    },
    // 其他
    {
      group: 'other',
      items: [
        {
          icon: <Quote className="w-4 h-4" />,
          title: '引用',
          onClick: () => (editor as any).chain().focus().toggleBlockquote().run(),
          isActive: () => (editor as any).isActive('blockquote'),
        },
        {
          icon: <Code className="w-4 h-4" />,
          title: '代码块',
          onClick: () => (editor as any).chain().focus().toggleCodeBlock().run(),
          isActive: () => (editor as any).isActive('codeBlock'),
        },
        {
          icon: <Link className="w-4 h-4" />,
          title: '插入链接',
          onClick: () => {
            const url = window.prompt('请输入链接地址:');
            if (url) {
              (editor as any).chain().focus().setLink({ href: url }).run();
            }
          },
          isActive: () => (editor as any).isActive('link'),
        },
      ],
    },
  ];

  return (
    <div className="flex items-center gap-1 p-2 border-b border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800">
      {buttons.map((buttonGroup) => (
        <div key={buttonGroup.group} className="flex items-center gap-1">
          {buttonGroup.items.map((item, index) => (
            <Button
              key={index}
              variant="ghost"
              size="sm"
              title={item.title}
              disabled={'disabled' in item ? item.disabled : false}
              className={'isActive' in item && item.isActive && item.isActive() ? 'bg-blue-100 dark:bg-blue-900' : ''}
              onClick={item.onClick}
            >
              {item.icon}
            </Button>
          ))}
          <div className="w-px h-6 bg-gray-200 dark:bg-gray-700 mx-2" />
        </div>
      ))}

      {/* 右侧功能按钮 */}
      <div className="flex items-center gap-1 ml-auto">
        <Button
          variant="ghost"
          size="sm"
          title={isDarkMode ? '切换到亮色模式' : '切换到暗色模式'}
          onClick={onToggleDarkMode}
        >
          {isDarkMode ? <Sun className="w-4 h-4" /> : <Moon className="w-4 h-4" />}
        </Button>
        <Button
          variant="ghost"
          size="sm"
          title={isFullscreen ? '退出全屏' : '全屏模式'}
          onClick={onToggleFullscreen}
        >
          {isFullscreen ? <Minimize2 className="w-4 h-4" /> : <Maximize2 className="w-4 h-4" />}
        </Button>
      </div>
    </div>
  );
};

export default Toolbar;