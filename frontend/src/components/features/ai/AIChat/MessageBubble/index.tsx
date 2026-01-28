import React from 'react';
import { Copy, Trash2, RotateCcw } from 'lucide-react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import rehypeHighlight from 'rehype-highlight';
import 'highlight.js/styles/github-dark.css';
import Button from '@/components/common/Button';
import type { ChatMessage } from '@/types';

/**
 * 消息气泡组件
 */
interface MessageBubbleProps {
  message: ChatMessage;
  onCopy?: (content: string) => void;
  onDelete?: (messageId: number) => void;
  onRegenerate?: (messageId: number) => void;
  showActions?: boolean;
}

export const MessageBubble: React.FC<MessageBubbleProps> = ({
  message,
  onCopy,
  onDelete,
  onRegenerate,
  showActions = true,
}) => {
  const isUser = message.role === 'user';

  const handleCopy = () => {
    navigator.clipboard.writeText(message.content);
    onCopy?.(message.content);
  };

  const handleDelete = () => {
    onDelete?.(message.id);
  };

  const handleRegenerate = () => {
    onRegenerate?.(message.id);
  };

  // Markdown组件配置
  const markdownComponents = {
    // 代码块
    code: ({ node, inline, className, children, ...props }: any) => {
      const match = /language-(\w+)/.exec(className || '');
      return !inline && match ? (
        <code className={className} {...props}>
          {children}
        </code>
      ) : (
        <code className="bg-gray-300 dark:bg-gray-600 px-1 py-0.5 rounded text-sm" {...props}>
          {children}
        </code>
      );
    },
    // 代码块容器
    pre: ({ children }: any) => (
      <pre className="bg-gray-900 dark:bg-gray-950 rounded-lg p-4 overflow-x-auto my-2">
        {children}
      </pre>
    ),
    // 标题
    h1: ({ children }: any) => <h1 className="text-2xl font-bold mt-4 mb-2">{children}</h1>,
    h2: ({ children }: any) => <h2 className="text-xl font-bold mt-3 mb-2">{children}</h2>,
    h3: ({ children }: any) => <h3 className="text-lg font-bold mt-2 mb-1">{children}</h3>,
    // 列表
    ul: ({ children }: any) => <ul className="list-disc list-inside my-2">{children}</ul>,
    ol: ({ children }: any) => <ol className="list-decimal list-inside my-2">{children}</ol>,
    li: ({ children }: any) => <li className="ml-2">{children}</li>,
    // 表格
    table: ({ children }: any) => (
      <div className="overflow-x-auto my-2">
        <table className="min-w-full border-collapse">{children}</table>
      </div>
    ),
    thead: ({ children }: any) => <thead className="bg-gray-300 dark:bg-gray-600">{children}</thead>,
    tbody: ({ children }: any) => <tbody>{children}</tbody>,
    tr: ({ children }: any) => <tr className="border-b border-gray-400 dark:border-gray-600">{children}</tr>,
    th: ({ children }: any) => <th className="px-4 py-2 text-left">{children}</th>,
    td: ({ children }: any) => <td className="px-4 py-2">{children}</td>,
    // 引用
    blockquote: ({ children }: any) => (
      <blockquote className="border-l-4 border-gray-400 dark:border-gray-500 pl-4 my-2 italic">
        {children}
      </blockquote>
    ),
    // 链接
    a: ({ href, children }: any) => (
      <a href={href} className="text-blue-400 hover:text-blue-300 underline" target="_blank" rel="noopener noreferrer">
        {children}
      </a>
    ),
    // 粗体和斜体
    strong: ({ children }: any) => <strong className="font-bold">{children}</strong>,
    em: ({ children }: any) => <em className="italic">{children}</em>,
    // 分割线
    hr: () => <hr className="my-4 border-gray-400 dark:border-gray-600" />,
    // 段落
    p: ({ children }: any) => <p className="my-1">{children}</p>,
  };

  return (
    <div className={`flex flex-col mb-4 ${isUser ? 'items-end' : 'items-start'} group`}>
      {/* 消息气泡 */}
      <div
        className={`max-w-2xl rounded-lg p-4 ${
          isUser
            ? 'bg-blue-500 text-white'
            : 'bg-gray-200 dark:bg-gray-700 text-gray-900 dark:text-white'
        }`}
      >
        {/* 消息内容 */}
        {isUser ? (
          // 用户消息显示纯文本
          <p className="whitespace-pre-wrap break-words">{message.content}</p>
        ) : (
          // AI助手消息显示Markdown渲染
          <div className="prose prose-sm dark:prose-invert max-w-none">
            <ReactMarkdown
              remarkPlugins={[remarkGfm]}
              rehypePlugins={[rehypeHighlight]}
              components={markdownComponents}
            >
              {message.content}
            </ReactMarkdown>
          </div>
        )}

        {/* 时间戳 */}
        <p className={`text-xs mt-2 opacity-70 ${isUser ? 'text-blue-100' : 'text-gray-500 dark:text-gray-400'}`}>
          {new Date(message.created_at).toLocaleTimeString('zh-CN')}
        </p>
      </div>

      {/* 操作按钮 - 放在气泡正下方 */}
      {showActions && (
        <div className="flex items-center gap-1 mt-1 opacity-0 group-hover:opacity-100 transition-opacity">
          {/* 复制按钮 */}
          <button
            onClick={handleCopy}
            title="复制"
            className={`p-1.5 rounded-lg transition-all ${
              isUser
                ? 'bg-blue-500/80 text-white hover:bg-blue-600'
                : 'bg-gray-200/80 text-gray-600 hover:bg-gray-300 dark:bg-gray-700/80 dark:text-gray-300 dark:hover:bg-gray-600'
            }`}
          >
            <Copy className="w-3.5 h-3.5" />
          </button>

          {/* 重新生成按钮 - 仅AI消息显示 */}
          {!isUser && onRegenerate && (
            <button
              onClick={handleRegenerate}
              title="重新生成"
              className="p-1.5 rounded-lg transition-all bg-gray-200/80 text-gray-600 hover:bg-gray-300 dark:bg-gray-700/80 dark:text-gray-300 dark:hover:bg-gray-600"
            >
              <RotateCcw className="w-3.5 h-3.5" />
            </button>
          )}

          {/* 删除按钮 */}
          {onDelete && (
            <button
              onClick={handleDelete}
              title="删除"
              className="p-1.5 rounded-lg transition-all bg-red-500/80 text-white hover:bg-red-600"
            >
              <Trash2 className="w-3.5 h-3.5" />
            </button>
          )}
        </div>
      )}
    </div>
  );
};

export default MessageBubble;