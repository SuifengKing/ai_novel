/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState, useEffect, useCallback } from 'react';
import { useParams } from 'react-router-dom';
import toast from '@/utils/toast';
import aiService from '@/services/aiService';
import ChatInterface from '@/components/features/ai/AIChat/ChatInterface';
import SessionList from '@/components/features/ai/AIChat/SessionList';
import TemplateSelector from '@/components/features/ai/AIChat/TemplateSelector';
import type { ChatMessage } from '@/types';

/**
 * AI对话页面
 */
export default function AIChat() {
  const { projectId } = useParams<{ projectId: string }>();
  const [sessions, setSessions] = useState<any[]>([]);
  const [currentSessionId, setCurrentSessionId] = useState<number | null>(null);
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [isTyping, setIsTyping] = useState(false);
  const [selectedTemplateId, setSelectedTemplateId] = useState<number | undefined>();

  // 加载会话列表
  const loadSessions = useCallback(async () => {
    try {
      const data = await aiService.getSessions(Number(projectId));
      setSessions(data);
    } catch (error) {
      toast.error('加载会话列表失败');
    }
  }, [projectId]);

  // 加载消息
  const loadMessages = async (sessionId: number) => {
    try {
      const data = await aiService.getMessages(sessionId);
      setMessages(data);
    } catch (error) {
      toast.error('加载消息失败');
    }
  };

  useEffect(() => {
    if (projectId) {
      loadSessions().catch(() => {});
    }
  }, [projectId, loadSessions]);

  // 创建新会话
  const createNewSession = async () => {
    try {
      const session = await aiService.createSession(Number(projectId), selectedTemplateId);
      setSessions([session, ...sessions]);
      setCurrentSessionId(session.id);
      setMessages([]);
      toast.success('创建对话成功');
    } catch (error) {
      toast.error('创建会话失败');
    }
  };

  // 选择会话
  const selectSession = async (sessionId: number) => {
    setCurrentSessionId(sessionId);
    await loadMessages(sessionId);
  };

  // 删除会话
  const deleteSession = async (sessionId: number) => {
    try {
      await aiService.deleteSession(sessionId);
      setSessions(sessions.filter((s) => s.id !== sessionId));
      if (currentSessionId === sessionId) {
        setCurrentSessionId(null);
        setMessages([]);
      }
      toast.success('删除会话成功');
    } catch (error) {
      toast.error('删除会话失败');
    }
  };

  // 发送消息
  const sendMessage = async () => {
    if (!inputValue.trim() || !currentSessionId) return;

    const userMessage = inputValue;
    setInputValue('');
    setIsLoading(true);
    setIsTyping(true);

    // 添加用户消息
    setMessages((prev) => [
      ...prev,
      {
        id: Date.now(),
        session_id: currentSessionId,
        role: 'user',
        content: userMessage,
        created_at: new Date().toISOString(),
      },
    ]);

    // 发送消息并获取流式响应
    let assistantMessage = '';
    await aiService.sendMessage(
      currentSessionId,
      userMessage,
      (chunk) => {
        assistantMessage += chunk;
        setMessages((prev) => {
          const newMessages = [...prev];
          const lastMessage = newMessages[newMessages.length - 1];
          if (lastMessage && lastMessage.role === 'assistant') {
            lastMessage.content = assistantMessage;
          } else {
            newMessages.push({
              id: Date.now(),
              session_id: currentSessionId,
              role: 'assistant',
              content: assistantMessage,
              created_at: new Date().toISOString(),
            });
          }
          return newMessages;
        });
      },
      () => {
        setIsLoading(false);
        setIsTyping(false);
      },
      () => {
        toast.error('发送消息失败');
        setIsLoading(false);
        setIsTyping(false);
      }
    );
  };

  // 复制消息
  const handleCopyMessage = (content: string) => {
    toast.success('已复制到剪贴板');
  };

  // 删除消息
  const handleDeleteMessage = (messageId: number) => {
    setMessages((prev) => prev.filter((msg) => msg.id !== messageId));
    toast.success('消息已删除');
  };

  // 重新生成消息
  const handleRegenerateMessage = (messageId: number) => {
    // 找到要重新生成的消息及其之前的所有消息
    const messageIndex = messages.findIndex((msg) => msg.id === messageId);
    if (messageIndex === -1) return;

    const messagesToKeep = messages.slice(0, messageIndex);
    setMessages(messagesToKeep);

    // 重新发送之前的消息
    if (messagesToKeep.length > 0) {
      const lastMessage = messagesToKeep[messagesToKeep.length - 1];
      if (lastMessage.role === 'user') {
        setInputValue(lastMessage.content);
        setTimeout(() => {
          sendMessage();
        }, 100);
      }
    }
  };

  return (
    <div className="h-full flex">
      {/* 左侧会话列表 */}
      <div className="w-80 flex-shrink-0">
        <SessionList
          sessions={sessions}
          currentSessionId={currentSessionId}
          onSelectSession={selectSession}
          onCreateSession={createNewSession}
          onDeleteSession={deleteSession}
        />
      </div>

      {/* 右侧对话区域 */}
      <div className="flex-1 flex flex-col">
        {/* 顶部工具栏 */}
        <div className="flex items-center justify-between p-4 border-b border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-900">
          <h2 className="text-lg font-semibold text-gray-900 dark:text-white">
            AI 对话
          </h2>
          <TemplateSelector
            selectedTemplateId={selectedTemplateId}
            onSelectTemplate={setSelectedTemplateId}
          />
        </div>

        {/* 聊天界面 */}
        {currentSessionId ? (
          <ChatInterface
            messages={messages}
            isTyping={isTyping}
            inputValue={inputValue}
            isLoading={isLoading}
            onInputChange={setInputValue}
            onSendMessage={sendMessage}
            onCopyMessage={handleCopyMessage}
            onDeleteMessage={handleDeleteMessage}
            onRegenerateMessage={handleRegenerateMessage}
          />
        ) : (
          <div className="flex-1 flex items-center justify-center bg-white dark:bg-gray-900">
            <div className="text-center">
              <div className="text-6xl mb-4">💬</div>
              <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">
                开始对话
              </h3>
              <p className="text-gray-600 dark:text-gray-400 mb-6">
                选择一个对话或创建新对话开始与AI交流
              </p>
              <button
                onClick={createNewSession}
                className="px-6 py-3 bg-blue-500 text-white rounded-lg hover:bg-blue-600 transition-colors"
              >
                新建对话
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}