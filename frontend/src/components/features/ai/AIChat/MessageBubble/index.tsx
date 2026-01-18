import React from 'react';
import { Copy, Trash2, RotateCcw } from 'lucide-react';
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

  return (
    <div className={`flex mb-4 ${isUser ? 'justify-end' : 'justify-start'} group`}>
      <div
        className={`relative max-w-2xl rounded-lg p-4 ${
          isUser
            ? 'bg-blue-500 text-white'
            : 'bg-gray-200 dark:bg-gray-700 text-gray-900 dark:text-white'
        }`}
      >
        {/* 消息内容 */}
        <p className="whitespace-pre-wrap break-words">{message.content}</p>

        {/* 时间戳 */}
        <p className={`text-xs mt-2 opacity-70 ${isUser ? 'text-blue-100' : 'text-gray-500 dark:text-gray-400'}`}>
          {new Date(message.created_at).toLocaleTimeString('zh-CN')}
        </p>

        {/* 操作按钮 */}
        {showActions && (
          <div
            className={`absolute top-2 ${isUser ? 'right-2' : 'left-2'} opacity-0 group-hover:opacity-100 transition-opacity`}
          >
            <div className={`flex gap-1 ${isUser ? 'flex-row-reverse' : 'flex-row'}`}>
              <Button
                variant="ghost"
                size="sm"
                title="复制"
                onClick={handleCopy}
                className={`${isUser ? 'text-blue-100 hover:text-white' : 'text-gray-500 hover:text-gray-700 dark:text-gray-400 dark:hover:text-gray-200'}`}
              >
                <Copy className="w-4 h-4" />
              </Button>
              {!isUser && onRegenerate && (
                <Button
                  variant="ghost"
                  size="sm"
                  title="重新生成"
                  onClick={handleRegenerate}
                  className="text-gray-500 hover:text-gray-700 dark:text-gray-400 dark:hover:text-gray-200"
                >
                  <RotateCcw className="w-4 h-4" />
                </Button>
              )}
              {onDelete && (
                <Button
                  variant="ghost"
                  size="sm"
                  title="删除"
                  onClick={handleDelete}
                  className={`${isUser ? 'text-blue-100 hover:text-white' : 'text-gray-500 hover:text-gray-700 dark:text-gray-400 dark:hover:text-gray-200'}`}
                >
                  <Trash2 className="w-4 h-4" />
                </Button>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default MessageBubble;