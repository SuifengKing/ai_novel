/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState, useEffect, useCallback } from 'react';
import { ChevronDown, Settings, BookOpen, Book, Lightbulb, UserCircle } from 'lucide-react';
import { Header } from '@/components/layout/Header';
import { Sidebar } from '@/components/layout/Sidebar';
import toast from '@/utils/toast';
import aiService from '@/services/aiService';
import ChatInterface from '@/components/features/ai/AIChat/ChatInterface';
import SessionList from '@/components/features/ai/AIChat/SessionList';
import TemplateSelector from '@/components/features/ai/AIChat/TemplateSelector';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';
import type { ChatMessage, ChatSession, MenuItem } from '@/types';
import { ROUTES } from '@/constants/routes';

/**
 * AI对话页面(独立页面,不绑定项目)
 */
export default function AIChat() {
  const [sessions, setSessions] = useState<ChatSession[]>([]);
  const [currentSessionId, setCurrentSessionId] = useState<number | null>(null);
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [isTyping, setIsTyping] = useState(false);
  const [selectedTemplateId, setSelectedTemplateId] = useState<number | undefined>();
  
  // AI配置相关状态
  const [apiConfigs, setApiConfigs] = useState<any[]>([]);
  const [selectedConfigId, setSelectedConfigId] = useState<number | undefined>();
  const [configDropdownOpen, setConfigDropdownOpen] = useState(false);
  
  // 模型相关状态
  const [selectedModel, setSelectedModel] = useState<{ id: string; name: string; description?: string } | undefined>();
  const [availableModels, setAvailableModels] = useState<Array<{ id: string; name: string; description?: string }>>([]);
  const [modelDropdownOpen, setModelDropdownOpen] = useState(false);

  // 加载AI配置列表
  const loadAPIConfigs = useCallback(async () => {
    try {
      const configs = await aiService.getAPIConfigs();
      setApiConfigs(configs);
    } catch (error) {
      toast.error('加载AI配置失败');
    }
  }, []);

  // 全局菜单项
  const globalMenuItems: MenuItem[] = [
    { id: 'home', label: '首页', icon: <span className="text-xl">🏠</span>, path: ROUTES.HOME },
    { id: 'inspiration', label: '灵感生成器', icon: <span className="text-xl">💡</span>, path: ROUTES.INSPIRATION },
    { id: 'ai-chat', label: 'AI对话', icon: <span className="text-xl">💬</span>, path: ROUTES.AI_CHAT },
    { id: 'role-templates', label: '角色模板', icon: <span className="text-xl">🎭</span>, path: ROUTES.ROLE_TEMPLATES },
    { id: 'settings', label: '设置', icon: <span className="text-xl">⚙️</span>, path: ROUTES.SETTINGS },
  ];

  // 加载会话列表
  const loadSessions = useCallback(async () => {
    try {
      const data = await aiService.getSessions();
      setSessions(data);
    } catch (error) {
      toast.error('加载会话列表失败');
    }
  }, []);

  // 加载模型列表
  const loadModels = useCallback(async (configId: number) => {
    try {
      const models = await aiService.getModels(configId);
      setAvailableModels(models);
      setSelectedModel(undefined); // 清空模型选择,让用户重新选择
    } catch (error) {
      toast.error('加载模型列表失败');
      setAvailableModels([]);
      setSelectedModel(undefined);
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
    loadAPIConfigs();
    loadSessions();
  }, [loadAPIConfigs, loadSessions]);

  // 当选择的配置改变时,加载对应的模型列表
  useEffect(() => {
    if (selectedConfigId) {
      loadModels(selectedConfigId);
    } else {
      setAvailableModels([]);
      setSelectedModel(undefined);
    }
  }, [selectedConfigId, loadModels]);

  // 创建新会话
  const createNewSession = async () => {
    if (!selectedConfigId) {
      toast.error('请先选择AI配置');
      return;
    }

    try {
      const session = await aiService.createSession(selectedTemplateId, selectedConfigId);
      setSessions([session, ...sessions]);
      setCurrentSessionId(session.id);
      setMessages([]);
      toast.success('创建对话成功');
    } catch (error: any) {
      toast.error(error.message || '创建会话失败');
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

  // 更新会话
  const updateSession = async (sessionId: number, data: { session_name?: string }) => {
    try {
      const updatedSession = await aiService.updateSession(sessionId, data);
      setSessions(sessions.map((s) => (s.id === sessionId ? updatedSession : s)));
      toast.success('更新会话成功');
    } catch (error) {
      toast.error('更新会话失败');
    }
  };

  // 发送消息
  const sendMessage = async () => {
    if (!inputValue.trim() || !currentSessionId) return;
    
    if (!selectedModel) {
      toast.error('请先选择模型');
      return;
    }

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
        selectedModel.id,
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
        selectedConfigId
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
    <div className="min-h-screen bg-gray-50">
      {/* 顶部导航栏 */}
      <Header />

      <div className="flex pt-16">
        {/* 左侧全局侧边栏 */}
        <Sidebar
          menuItems={globalMenuItems}
          activeMenu="ai-chat"
          onMenuClick={(menuId) => {
            if (menuId === 'home') {
              window.location.href = ROUTES.HOME;
            } else if (menuId === 'inspiration') {
              window.location.href = ROUTES.INSPIRATION;
            } else if (menuId === 'role-templates') {
              window.location.href = ROUTES.ROLE_TEMPLATES;
            } else if (menuId === 'settings') {
              window.location.href = ROUTES.SETTINGS;
            }
          }}
        />

        {/* AI对话主区域 */}
        <div className="flex-1 ml-64 flex">
          {/* 左侧会话列表 */}
          <div className="w-80 flex-shrink-0 h-screen sticky top-16 border-r border-gray-200 dark:border-gray-700">
            <SessionList
              sessions={sessions}
              currentSessionId={currentSessionId}
              onSelectSession={selectSession}
              onCreateSession={createNewSession}
              onDeleteSession={deleteSession}
              onUpdateSession={updateSession}
            />
          </div>

          {/* 右侧对话区域 */}
          <div className="flex-1 flex flex-col h-[calc(100vh-4rem)]">
        {/* 顶部工具栏 */}
        <div className="flex items-center justify-between p-4 border-b border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-900 sticky top-16 z-10">
          <h2 className="text-lg font-semibold text-gray-900 dark:text-white">
            AI 对话
          </h2>
          <div className="flex items-center gap-4">
            {/* AI配置选择器 */}
            <div className="relative">
              <Button
                variant="ghost"
                onClick={() => setConfigDropdownOpen(!configDropdownOpen)}
                className="flex items-center gap-2"
              >
                <Settings className="w-4 h-4" />
                <span>{selectedConfigId 
                  ? apiConfigs.find(c => c.id === selectedConfigId)?.provider_name || '已选择配置'
                  : '选择AI配置'}</span>
                <ChevronDown className={`w-4 h-4 transition-transform ${configDropdownOpen ? 'rotate-180' : ''}`} />
              </Button>
              {configDropdownOpen && (
                <Card className="absolute top-full right-0 mt-2 w-64 z-10 p-2">
                  {apiConfigs.length === 0 ? (
                    <div className="px-3 py-2 text-sm text-gray-500 text-center">
                      暂无可用配置
                    </div>
                  ) : (
                    apiConfigs.map((config) => (
                      <button
                        key={config.id}
                        disabled={!config.is_enabled}
                        className={`w-full text-left px-3 py-2 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors ${
                          selectedConfigId === config.id 
                            ? 'bg-blue-50 dark:bg-blue-900 text-blue-600 dark:text-blue-400' 
                            : 'text-gray-900 dark:text-white'
                        } ${!config.is_enabled ? 'opacity-50 cursor-not-allowed' : ''}`}
                        onClick={() => {
                          if (config.is_enabled) {
                            setSelectedConfigId(config.id);
                            setConfigDropdownOpen(false);
                          }
                        }}
                      >
                        <div className="font-medium">{config.provider_name}</div>
                        <div className="text-xs text-gray-500">{config.api_url}</div>
                        {!config.is_enabled && (
                          <div className="text-xs text-red-500 mt-1">已禁用</div>
                        )}
                      </button>
                    ))
                  )}
                </Card>
              )}
            </div>

            {/* 模型选择器 */}
            <div className="relative">
              <Button
                variant="ghost"
                onClick={() => {
                  if (!selectedConfigId) {
                    toast.error('请先选择AI配置');
                    return;
                  }
                  setModelDropdownOpen(!modelDropdownOpen);
                }}
                disabled={!selectedConfigId}
                className="flex items-center gap-2"
              >
                <span>{selectedModel ? selectedModel.name : '选择模型'}</span>
                <ChevronDown className={`w-4 h-4 transition-transform ${modelDropdownOpen ? 'rotate-180' : ''}`} />
              </Button>
              {modelDropdownOpen && (
                <Card className="absolute top-full right-0 mt-2 w-64 z-10 p-2">
                  {availableModels.length === 0 ? (
                    <div className="px-3 py-2 text-sm text-gray-500 text-center">
                      暂无可用模型
                    </div>
                  ) : (
                    availableModels.map((model) => (
                      <button
                        key={model.id}
                        className={`w-full text-left px-3 py-2 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors ${
                          selectedModel?.id === model.id 
                            ? 'bg-blue-50 dark:bg-blue-900 text-blue-600 dark:text-blue-400' 
                            : 'text-gray-900 dark:text-white'
                        }`}
                        onClick={() => {
                          setSelectedModel(model);
                          setModelDropdownOpen(false);
                        }}
                      >
                        <div className="font-medium">{model.name}</div>
                        {model.description && (
                          <div className="text-xs text-gray-500">{model.description}</div>
                        )}
                      </button>
                    ))
                  )}
                </Card>
              )}
            </div>

            {/* 模板选择器 */}
            <TemplateSelector
              selectedTemplateId={selectedTemplateId}
              onSelectTemplate={setSelectedTemplateId}
            />
          </div>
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
      </div>
    </div>
  );
}