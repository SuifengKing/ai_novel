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
      const data = await aiService.getSessions();
      setSessions(data);
    } catch (error) {
      toast.error('加载会话列表失败');
    }
  }, []);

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
    try {
      await aiService.sendMessage(
        currentSessionId,
        userMessage,
        'gpt-3.5-turbo',
        (chunk: string) => {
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
        }
      );
      setIsLoading(false);
      setIsTyping(false);
    } catch (error) {
      toast.error('发送消息失败');
      setIsLoading(false);
      setIsTyping(false);
    }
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
    <div className="h-full flex bg-gradient-to-br from-slate-50 via-blue-50 to-purple-50 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900">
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
        <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200/50 dark:border-gray-700/50 bg-white/80 dark:bg-gray-800/80 backdrop-blur-md">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg shadow-lg shadow-blue-500/25">
              <span className="text-2xl">💬</span>
            </div>
            <h2 className="text-xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-400 dark:to-purple-400 bg-clip-text text-transparent">
              AI 对话
            </h2>
          </div>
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
          <div className="flex-1 flex items-center justify-center bg-white/50 dark:bg-gray-900/50 backdrop-blur-sm">
            <div className="text-center">
              <div className="relative inline-block mb-6">
                <div className="absolute inset-0 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full blur-2xl opacity-20 animate-pulse"></div>
                <div className="relative bg-gradient-to-br from-blue-100 to-purple-100 dark:from-blue-900/30 dark:to-purple-900/30 rounded-full p-8">
                  <span className="text-6xl">💬</span>
                </div>
              </div>
              <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-2">
                开始对话
              </h3>
              <p className="text-gray-600 dark:text-gray-400 mb-6">
                选择一个对话或创建新对话开始与AI交流
              </p>
              <button
                onClick={createNewSession}
                className="px-6 py-3 bg-gradient-to-r from-blue-500 to-purple-500 text-white rounded-lg hover:from-blue-600 hover:to-purple-600 shadow-lg shadow-blue-500/25 transition-all transform hover:scale-105"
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