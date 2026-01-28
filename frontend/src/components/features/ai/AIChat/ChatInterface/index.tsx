import React, { useRef, useEffect } from 'react';
import { Send, Paperclip } from 'lucide-react';
import Button from '@/components/common/Button';
import MessageBubble from '../MessageBubble';
import TypingIndicator from '../TypingIndicator';
import type { ChatMessage } from '@/types';

/**
 * 聊天界面组件
 */
interface ChatInterfaceProps {
  messages: ChatMessage[];
  isTyping: boolean;
  inputValue: string;
  isLoading: boolean;
  onInputChange: (value: string) => void;
  onSendMessage: () => void;
  onCopyMessage?: (content: string) => void;
  onDeleteMessage?: (messageId: number) => void;
  onRegenerateMessage?: (messageId: number) => void;
}

export const ChatInterface: React.FC<ChatInterfaceProps> = ({
  messages,
  isTyping,
  inputValue,
  isLoading,
  onInputChange,
  onSendMessage,
  onCopyMessage,
  onDeleteMessage,
  onRegenerateMessage,
}) => {
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const textareaRef = useRef<HTMLTextAreaElement>(null);

  // 自动滚动到底部
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isTyping]);

  // 处理输入框高度自适应
  useEffect(() => {
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto';
      textareaRef.current.style.height = `${Math.min(textareaRef.current.scrollHeight, 200)}px`;
    }
  }, [inputValue]);

  // 处理键盘事件
  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      onSendMessage();
    }
  };

  // 处理复制消息
  const handleCopyMessage = (content: string) => {
    navigator.clipboard.writeText(content);
    onCopyMessage?.(content);
  };

  return (
    <div className="h-full flex flex-col bg-white dark:bg-gray-900">
      {/* 消息列表区域 */}
      <div className="flex-1 overflow-auto p-6">
        {messages.length === 0 ? (
          <div className="h-full flex items-center justify-center">
            <div className="text-center">
              <div className="text-6xl mb-4">💬</div>
              <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">
                开始对话
              </h3>
              <p className="text-gray-600 dark:text-gray-400">
                输入消息开始与AI对话
              </p>
            </div>
          </div>
        ) : (
          <>
            {messages.map((message) => (
              <MessageBubble
                key={message.id}
                message={message}
                onCopy={handleCopyMessage}
                onDelete={onDeleteMessage}
                onRegenerate={onRegenerateMessage}
              />
            ))}

            {/* 打字动画 */}
            {isTyping && <TypingIndicator />}

            <div ref={messagesEndRef} />
          </>
        )}
      </div>

      {/* 输入区域 */}
      <div className="p-4 border-t border-gray-200 dark:border-gray-700">
        <div className="flex gap-3 items-end max-w-4xl mx-auto">
          {/* 附件按钮 */}
          <Button
            variant="ghost"
            size="sm"
            title="添加附件"
            className="flex-shrink-0"
          >
            <Paperclip className="w-5 h-5" />
          </Button>

          {/* 输入框 */}
          <div className="flex-1 relative">
            <textarea
              ref={textareaRef}
              className="w-full px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-xl resize-none focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white leading-relaxed"
              rows={1}
              value={inputValue}
              onChange={(e) => onInputChange(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="输入消息... (Shift+Enter 换行)"
              disabled={isLoading}
            />
          </div>

          {/* 发送按钮 */}
          <Button
            onClick={onSendMessage}
            disabled={isLoading || !inputValue.trim()}
            className="flex-shrink-0"
            icon={<Send className="w-5 h-5" />}
          >
            发送
          </Button>
        </div>

        {/* 提示信息 */}
        <div className="text-center mt-2">
          <p className="text-xs text-gray-500 dark:text-gray-400">
            按 Enter 发送,Shift+Enter 换行
          </p>
        </div>
      </div>
    </div>
  );
};

export default ChatInterface;