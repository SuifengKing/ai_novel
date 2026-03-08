/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState, useEffect } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import rehypeHighlight from 'rehype-highlight';
import 'highlight.js/styles/github-dark.css';
import { Lightbulb, FolderOpen, Book, Settings, Sparkles, Heart, Trash2, Plus, Wand2, X, UserCircle } from 'lucide-react';
import { Header } from '@/components/layout/Header';
import { Sidebar } from '@/components/layout/Sidebar';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';
import Loading from '@/components/common/Loading';
import toast from '@/utils/toast';
import aiService from '@/services/aiService';
import inspirationService from '@/services/inspirationService';
import { ROUTES } from '@/constants/routes';
import type { MenuItem } from '@/types';
import type { Inspiration } from '@/types/inspiration';
import { PRESET_STYLES } from '@/types/inspiration';

/**
 * 灵感生成器页面
 * 支持灵感生成、持久化存储和收藏功能
 */
export default function Inspiration() {
  // 关键词和提示词
  const [keywords, setKeywords] = useState<string[]>([]);
  const [currentKeyword, setCurrentKeyword] = useState('');
  const [customPrompt, setCustomPrompt] = useState('');
  
  // 生成设置
  const [count, setCount] = useState(5);
  const [style, setStyle] = useState('创意');
  const [customStyle, setCustomStyle] = useState(''); // 自定义风格输入
  const [isLoading, setIsLoading] = useState(false);
  
  // 生成结果
  const [results, setResults] = useState<Inspiration[]>([]);
  
  // 收藏列表（从数据库加载）
  const [favoriteList, setFavoriteList] = useState<Inspiration[]>([]);
  const [loadingFavorites, setLoadingFavorites] = useState(false);
  
  // AI配置相关
  const [apiConfigs, setApiConfigs] = useState<any[]>([]);
  const [selectedApiConfigId, setSelectedApiConfigId] = useState<number | null>(null);
  const [selectedModel, setSelectedModel] = useState<string>('gpt-3.5-turbo');
  const [models, setModels] = useState<Array<{ id: string; name: string; description?: string }>>([]);
  const [loadingConfigs, setLoadingConfigs] = useState(false);

  // 加载AI配置列表
  useEffect(() => {
    loadApiConfigs();
    loadFavoriteList();
  }, []);

  // 加载模型列表
  useEffect(() => {
    if (selectedApiConfigId) {
      loadModels(selectedApiConfigId);
    }
  }, [selectedApiConfigId]);

  /**
   * 加载AI配置列表
   */
  const loadApiConfigs = async () => {
    setLoadingConfigs(true);
    try {
      const configs = await aiService.getAPIConfigs();
      setApiConfigs(configs);
      // 默认选择第一个启用的配置
      const enabledConfig = configs.find((c) => c.is_enabled);
      if (enabledConfig) {
        setSelectedApiConfigId(enabledConfig.id);
      }
    } catch (error) {
      toast.error('加载AI配置失败');
    } finally {
      setLoadingConfigs(false);
    }
  };

  /**
   * 加载模型列表
   */
  const loadModels = async (configId: number) => {
    try {
      const modelList = await aiService.getModels(configId);
      setModels(modelList);
      if (modelList.length > 0) {
        setSelectedModel(modelList[0].id);
      }
    } catch (error) {
      toast.error('加载模型列表失败');
    }
  };

  /**
   * 加载收藏的灵感列表
   */
  const loadFavoriteList = async () => {
    setLoadingFavorites(true);
    try {
      const response = await inspirationService.getList({ is_favorite: true, page_size: 20 });
      setFavoriteList(response.items);
    } catch (error) {
      console.error('加载收藏列表失败:', error);
    } finally {
      setLoadingFavorites(false);
    }
  };

  // 全局菜单项
  const globalMenuItems: MenuItem[] = [
    { id: 'home', label: '首页', icon: <span className="text-xl">🏠</span>, path: ROUTES.HOME },
    { id: 'inspiration', label: '灵感生成器', icon: <span className="text-xl">💡</span>, path: ROUTES.INSPIRATION },
    { id: 'ai-chat', label: 'AI对话', icon: <span className="text-xl">💬</span>, path: ROUTES.AI_CHAT },
    { id: 'role-templates', label: '角色模板', icon: <span className="text-xl">🎭</span>, path: ROUTES.ROLE_TEMPLATES },
    { id: 'settings', label: '设置', icon: <span className="text-xl">⚙️</span>, path: ROUTES.SETTINGS },
  ];

  /**
   * 添加关键词
   */
  const addKeyword = () => {
    if (currentKeyword.trim() && !keywords.includes(currentKeyword.trim())) {
      setKeywords([...keywords, currentKeyword.trim()]);
      setCurrentKeyword('');
    }
  };

  /**
   * 移除关键词
   */
  const removeKeyword = (keyword: string) => {
    setKeywords(keywords.filter((k) => k !== keyword));
  };

  /**
   * 键盘事件处理
   */
  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter') {
      addKeyword();
    }
  };

  /**
   * 获取当前选中的风格
   */
  const getCurrentStyle = (): string | undefined => {
    // 如果有自定义风格输入，优先使用自定义风格
    if (customStyle.trim()) {
      return customStyle.trim();
    }
    // 否则使用预设风格
    return style || undefined;
  };

  /**
   * 生成灵感
   */
  const generateInspiration = async () => {
    if (keywords.length === 0 && !customPrompt.trim()) {
      toast.error('请至少输入关键词或自定义提示词');
      return;
    }

    if (!selectedApiConfigId) {
      toast.error('请选择AI配置');
      return;
    }

    setIsLoading(true);
    try {
      // 获取当前风格
      const currentStyle = getCurrentStyle();
      
      // 构建custom_prompt：将风格、关键词和自定义提示词组合成字符串
      let promptParts: string[] = [];
      if (currentStyle) {
        promptParts.push(`风格：${currentStyle}`);
      }
      
      if (keywords.length > 0) {
        promptParts.push(`关键词：${keywords.join('、')}`);
      }
      
      if (customPrompt.trim()) {
        promptParts.push(`额外要求：${customPrompt.trim()}`);
      }
      
      const finalPrompt = `${promptParts.join('\n')}\n\n请根据以上信息，生成${count}个富有创意的故事灵感。`;
      
      // 构建标题
      let title: string | undefined;
      const titleParts: string[] = [];
      if (currentStyle) {
        titleParts.push(`${currentStyle}风格灵感`);
      }
      if (keywords.length > 0) {
        titleParts.push(keywords.slice(0, 3).join('、'));
      }
      title = titleParts.length > 0 ? titleParts.join(' - ') : undefined;
      
      // 调用后端API生成并保存灵感
      const inspiration = await inspirationService.create({
        api_config_id: selectedApiConfigId,
        custom_prompt: finalPrompt,
        count,
        model_name: selectedModel,
        keywords: keywords.length > 0 ? keywords : undefined,
        style: currentStyle,
        title,
      });
      
      // 将新生成的灵感添加到结果列表
      setResults([inspiration, ...results]);
      
      toast.success('灵感生成并保存成功');
    } catch (error) {
      console.error('生成失败:', error);
      toast.error('生成失败');
    } finally {
      setIsLoading(false);
    }
  };

  /**
   * 收藏/取消收藏灵感
   */
  const toggleFavorite = async (inspiration: Inspiration) => {
    try {
      const result = await inspirationService.toggleFavorite(inspiration.id, !inspiration.is_favorite);
      
      // 更新结果列表中的收藏状态
      setResults(results.map(r => 
        r.id === inspiration.id ? { ...r, is_favorite: result.is_favorite } : r
      ));
      
      // 重新加载收藏列表
      loadFavoriteList();
      
      toast.success(result.is_favorite ? '已收藏' : '已取消收藏');
    } catch (error) {
      toast.error('操作失败');
    }
  };

  /**
   * 删除灵感
   */
  const deleteInspiration = async (id: number, isFromFavorite: boolean = false) => {
    try {
      await inspirationService.delete(id);
      
      if (isFromFavorite) {
        // 从收藏列表中移除
        setFavoriteList(favoriteList.filter(r => r.id !== id));
      } else {
        // 从结果列表中移除
        setResults(results.filter(r => r.id !== id));
      }
      
      toast.success('已删除');
    } catch (error) {
      toast.error('删除失败');
    }
  };

  /**
   * 预设风格点击处理
   */
  const handlePresetStyleClick = (styleName: string) => {
    if (style === styleName && !customStyle.trim()) {
      // 如果点击的是当前选中的风格，取消选择
      setStyle('');
    } else {
      setStyle(styleName);
      setCustomStyle(''); // 清除自定义风格
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-purple-50 dark:from-slate-900 dark:via-blue-950 dark:to-purple-950">
      {/* 顶部导航栏 */}
      <Header />

      <div className="flex pt-16">
        {/* 左侧全局侧边栏 */}
        <Sidebar
          menuItems={globalMenuItems}
          activeMenu="inspiration"
          onMenuClick={(menuId) => {
            if (menuId === 'home') {
              window.location.href = ROUTES.HOME;
            } else if (menuId === 'ai-chat') {
              window.location.href = ROUTES.AI_CHAT;
            } else if (menuId === 'role-templates') {
              window.location.href = ROUTES.ROLE_TEMPLATES;
            } else if (menuId === 'settings') {
              window.location.href = ROUTES.SETTINGS;
            }
          }}
        />

        {/* 主内容区域 */}
        <main className="flex-1 ml-64 p-8">
          {/* 页面标题 */}
          <div className="mb-8">
            <div className="flex items-center gap-3 mb-2">
              <div className="p-3 bg-gradient-to-br from-yellow-400 to-orange-500 rounded-xl shadow-lg">
                <Lightbulb className="w-8 h-8 text-white" />
              </div>
              <h1 className="text-4xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
                灵感生成器
              </h1>
            </div>
            <p className="text-gray-600 dark:text-gray-400 ml-14">输入关键词，AI 帮你激发创意灵感</p>
          </div>

          <div className="flex gap-6">
            {/* 左侧：输入区域 */}
            <div className="w-96 flex flex-col gap-5">
              {/* 关键词卡片 */}
              <Card className="p-6 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-xl">
                <div className="flex items-center gap-2 mb-4">
                  <Sparkles className="w-5 h-5 text-purple-500" />
                  <h2 className="text-lg font-semibold text-gray-900 dark:text-white">关键词</h2>
                </div>
                <div className="flex gap-2 mb-4">
                  <input
                    type="text"
                    className="flex-1 px-4 py-3 border-2 border-gray-200 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-purple-500 focus:border-transparent dark:bg-gray-700 dark:text-white transition-all"
                    value={currentKeyword}
                    onChange={(e) => setCurrentKeyword(e.target.value)}
                    onKeyPress={handleKeyPress}
                    placeholder="输入关键词..."
                  />
                  <Button 
                    onClick={addKeyword}
                    className="px-4 py-3 bg-gradient-to-r from-purple-500 to-pink-500 hover:from-purple-600 hover:to-pink-600 text-white rounded-xl border-0 shadow-lg"
                  >
                    <Plus className="w-5 h-5" />
                  </Button>
                </div>
                <div className="flex flex-wrap gap-2">
                  {keywords.map((keyword) => (
                    <span
                      key={keyword}
                      className="inline-flex items-center gap-1 px-4 py-2 bg-gradient-to-r from-purple-100 to-pink-100 dark:from-purple-900/50 dark:to-pink-900/50 text-purple-700 dark:text-purple-300 rounded-full text-sm font-medium shadow-md hover:shadow-lg transition-all cursor-default"
                    >
                      {keyword}
                      <button
                        className="ml-1 hover:text-purple-900 dark:hover:text-purple-100 transition-colors"
                        onClick={() => removeKeyword(keyword)}
                      >
                        ×
                      </button>
                    </span>
                  ))}
                </div>
              </Card>

              {/* 自定义提示词卡片 */}
              <Card className="p-6 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-xl">
                <div className="flex items-center gap-2 mb-4">
                  <Lightbulb className="w-5 h-5 text-orange-500" />
                  <h2 className="text-lg font-semibold text-gray-900 dark:text-white">自定义提示词</h2>
                  <span className="ml-auto text-xs text-gray-500 dark:text-gray-400">可选</span>
                </div>
                <textarea
                  className="w-full px-4 py-3 border-2 border-gray-200 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-orange-500 focus:border-transparent dark:bg-gray-700 dark:text-white transition-all resize-none"
                  rows={4}
                  value={customPrompt}
                  onChange={(e) => setCustomPrompt(e.target.value)}
                  placeholder="例如：主角是勇敢的少年，故事发生在未来的太空城市，包含友情和成长的主题..."
                />
                <p className="text-xs text-gray-500 dark:text-gray-400 mt-2">
                  详细描述你的需求，让AI生成更符合预期的内容
                </p>
              </Card>

              {/* AI配置卡片 */}
              <Card className="p-6 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-xl">
                <div className="flex items-center gap-2 mb-4">
                  <Wand2 className="w-5 h-5 text-purple-500" />
                  <h2 className="text-lg font-semibold text-gray-900 dark:text-white">AI配置</h2>
                </div>
                <div className="space-y-4">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                      AI配置 <span className="text-red-500">*</span>
                    </label>
                    {loadingConfigs ? (
                      <Loading />
                    ) : (
                      <select
                        className="w-full px-4 py-2.5 border-2 border-gray-200 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-purple-500 focus:border-transparent dark:bg-gray-700 dark:text-white transition-all"
                        value={selectedApiConfigId || ''}
                        onChange={(e) => setSelectedApiConfigId(Number(e.target.value))}
                      >
                        <option value="">请选择AI配置</option>
                        {apiConfigs.map((config) => (
                          <option key={config.id} value={config.id}>
                            {config.provider_name} - {config.is_enabled ? '启用' : '禁用'}
                          </option>
                        ))}
                      </select>
                    )}
                  </div>
                  <div>
                    <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                      模型 <span className="text-red-500">*</span>
                    </label>
                    <select
                      className="w-full px-4 py-2.5 border-2 border-gray-200 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-purple-500 focus:border-transparent dark:bg-gray-700 dark:text-white transition-all"
                      value={selectedModel}
                      onChange={(e) => setSelectedModel(e.target.value)}
                      disabled={!selectedApiConfigId}
                    >
                      {models.length === 0 ? (
                        <option value="">请先选择AI配置</option>
                      ) : (
                        models.map((model) => (
                          <option key={model.id} value={model.id}>
                            {model.name}
                            {model.description && ` - ${model.description}`}
                          </option>
                        ))
                      )}
                    </select>
                  </div>
                </div>
              </Card>

              {/* 生成设置卡片 */}
              <Card className="p-6 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-xl">
                <div className="flex items-center gap-2 mb-4">
                  <Sparkles className="w-5 h-5 text-purple-500" />
                  <h2 className="text-lg font-semibold text-gray-900 dark:text-white">生成设置</h2>
                </div>
                <div className="space-y-5">
                  <div>
                    <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                      生成数量
                    </label>
                    <div className="flex items-center gap-3">
                      <input
                        type="range"
                        min="1"
                        max="10"
                        value={count}
                        onChange={(e) => setCount(Number(e.target.value))}
                        className="flex-1 h-2 bg-gray-200 dark:bg-gray-700 rounded-lg appearance-none cursor-pointer"
                      />
                      <span className="text-2xl font-bold text-purple-600 dark:text-purple-400 w-8 text-center">{count}</span>
                    </div>
                  </div>
                  
                  {/* 风格选择器 - 支持预设和自定义 */}
                  <div>
                    <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-3">
                      风格选择 <span className="text-xs text-gray-400">（可选）</span>
                    </label>
                    <div className="grid grid-cols-5 gap-2 mb-3">
                      {PRESET_STYLES.map((s) => (
                        <button
                          key={s.name}
                          className={`px-2 py-2 rounded-lg text-xs font-medium transition-all ${
                            style === s.name && !customStyle.trim()
                              ? `bg-gradient-to-r ${s.color} text-white shadow-lg scale-105`
                              : 'bg-gray-100 dark:bg-gray-700 text-gray-700 dark:text-gray-300 hover:bg-gray-200 dark:hover:bg-gray-600'
                          }`}
                          onClick={() => handlePresetStyleClick(s.name)}
                        >
                          {s.icon} {s.name}
                        </button>
                      ))}
                    </div>
                    {/* 自定义风格输入 */}
                    <div className="relative">
                      <input
                        type="text"
                        className="w-full px-4 py-2.5 border-2 border-gray-200 dark:border-gray-600 rounded-xl focus:ring-2 focus:ring-purple-500 focus:border-transparent dark:bg-gray-700 dark:text-white transition-all pr-10"
                        placeholder="或输入自定义风格..."
                        value={customStyle}
                        onChange={(e) => {
                          setCustomStyle(e.target.value);
                          if (e.target.value.trim()) {
                            setStyle(''); // 清除预设选择
                          }
                        }}
                      />
                      {customStyle && (
                        <button
                          className="absolute right-3 top-1/2 -translate-y-1/2 text-gray-400 hover:text-gray-600 dark:hover:text-gray-200"
                          onClick={() => setCustomStyle('')}
                        >
                          <X className="w-4 h-4" />
                        </button>
                      )}
                    </div>
                    {/* 当前风格显示 */}
                    {getCurrentStyle() && (
                      <div className="text-sm text-gray-500 dark:text-gray-400 mt-2">
                        当前风格：
                        <span className="font-medium text-gray-700 dark:text-gray-300 ml-1">
                          {getCurrentStyle()}
                        </span>
                      </div>
                    )}
                  </div>
                </div>
                <Button 
                  onClick={generateInspiration} 
                  disabled={isLoading || (keywords.length === 0 && !customPrompt.trim()) || !selectedApiConfigId}
                  className="w-full mt-6 py-4 bg-gradient-to-r from-purple-500 via-pink-500 to-orange-500 hover:from-purple-600 hover:via-pink-600 hover:to-orange-600 text-white rounded-xl border-0 shadow-xl text-lg font-semibold transition-all disabled:opacity-50 disabled:cursor-not-allowed"
                >
                  {isLoading ? (
                    <div className="flex items-center justify-center gap-2">
                      <Loading />
                      <span>生成中...</span>
                    </div>
                  ) : (
                    <div className="flex items-center justify-center gap-2">
                      <Sparkles className="w-5 h-5" />
                      <span>生成灵感</span>
                    </div>
                  )}
                </Button>
              </Card>

              {/* 收藏卡片 */}
              <Card className="p-6 flex-1 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-xl">
                <div className="flex items-center gap-2 mb-4">
                  <Heart className="w-5 h-5 text-red-500" />
                  <h2 className="text-lg font-semibold text-gray-900 dark:text-white">已收藏</h2>
                  <span className="ml-auto text-sm text-gray-500 dark:text-gray-400">
                    {favoriteList.length} 个
                  </span>
                </div>
                <div className="space-y-3 overflow-auto max-h-80">
                  {loadingFavorites ? (
                    <div className="text-center py-4">
                      <Loading />
                    </div>
                  ) : favoriteList.length > 0 ? (
                    favoriteList.map((item) => (
                      <div 
                        key={item.id} 
                        className="p-4 bg-gradient-to-br from-red-50 to-pink-50 dark:from-red-900/20 dark:to-pink-900/20 rounded-xl border border-red-100 dark:border-red-800 hover:shadow-md transition-all cursor-pointer"
                        onClick={() => {
                          // 将收藏的灵感添加到结果列表中显示
                          setResults([item, ...results.filter(r => r.id !== item.id)]);
                        }}
                      >
                        <div className="flex justify-between items-start gap-3">
                          <div className="flex-1 min-w-0">
                            <p className="font-semibold text-gray-900 dark:text-white mb-1 truncate">{item.title}</p>
                            <p className="text-sm text-gray-600 dark:text-gray-400 line-clamp-2">
                              {item.content.substring(0, 100)}...
                            </p>
                          </div>
                          <Button
                            variant="text"
                            size="sm"
                            onClick={(e) => {
                              e.stopPropagation(); // 阻止事件冒泡，避免触发卡片点击
                              deleteInspiration(item.id, true);
                            }}
                            className="text-red-500 hover:text-red-700 hover:bg-red-100 dark:hover:bg-red-900/30 rounded-lg p-2"
                          >
                            <Trash2 className="w-4 h-4" />
                          </Button>
                        </div>
                      </div>
                    ))
                  ) : (
                    <div className="text-center py-8 text-gray-400 dark:text-gray-500">
                      <Heart className="w-12 h-12 mx-auto mb-3 opacity-50" />
                      <p>暂无收藏的灵感</p>
                      <p className="text-sm mt-1">生成的灵感可以收藏到这里</p>
                    </div>
                  )}
                </div>
              </Card>
            </div>

            {/* 右侧：结果区域 */}
            <div className="flex-1">
              <div className="flex items-center gap-2 mb-4">
                <Sparkles className="w-5 h-5 text-purple-500" />
                <h2 className="text-lg font-semibold text-gray-900 dark:text-white">生成结果</h2>
              </div>
              
              {isLoading ? (
                <Card className="p-8 bg-white/90 dark:bg-gray-800/90 backdrop-blur-sm border-0 shadow-xl">
                  <div className="flex flex-col items-center justify-center py-12">
                    <div className="relative mb-6">
                      <div className="w-20 h-20 border-4 border-purple-200 dark:border-purple-800 rounded-full"></div>
                      <div className="absolute top-0 left-0 w-20 h-20 border-4 border-transparent border-t-purple-500 rounded-full animate-spin"></div>
                      <div className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2">
                        <Sparkles className="w-8 h-8 text-purple-500 animate-pulse" />
                      </div>
                    </div>
                    <h3 className="text-xl font-semibold text-gray-900 dark:text-white mb-2">AI 正在生成创意灵感...</h3>
                    <p className="text-gray-600 dark:text-gray-400 text-sm">根据您的关键词和风格，正在构思精彩内容</p>
                    <div className="mt-6 flex gap-2">
                      {[1, 2, 3].map((i) => (
                        <div
                          key={i}
                          className="w-3 h-3 bg-purple-400 rounded-full animate-bounce"
                          style={{ animationDelay: `${i * 0.15}s` }}
                        />
                      ))}
                    </div>
                  </div>
                </Card>
              ) : results.length > 0 ? (
                <div className="space-y-4">
                  {results.map((result) => (
                    <Card 
                      key={result.id} 
                      className="p-6 bg-white/90 dark:bg-gray-800/90 backdrop-blur-sm border-0 shadow-xl"
                    >
                      <div className="flex justify-between items-start mb-4">
                        <div className="flex-1">
                          <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-2">
                            {result.title}
                          </h3>
                          {/* 显示风格 */}
                          {result.style && (
                            <div className="mb-2">
                              <span className="inline-block px-3 py-1 text-xs font-medium bg-gradient-to-r from-blue-100 to-cyan-100 dark:from-blue-900/50 dark:to-cyan-900/50 text-blue-700 dark:text-blue-300 rounded-full">
                                🎨 {result.style}风格
                              </span>
                            </div>
                          )}
                          {/* 显示关键词 */}
                          {result.keywords && result.keywords.length > 0 && (
                            <div className="flex flex-wrap gap-2 mb-2">
                              {result.keywords.map((keyword, kidx) => (
                                <span
                                  key={kidx}
                                  className="inline-block px-3 py-1 text-xs font-medium bg-gradient-to-r from-purple-100 to-pink-100 dark:from-purple-900/50 dark:to-pink-900/50 text-purple-700 dark:text-purple-300 rounded-full"
                                >
                                  #{keyword}
                                </span>
                              ))}
                            </div>
                          )}
                          {/* 显示自定义提示词 */}
                          {result.custom_prompt && (
                            <div className="mt-2 p-2 bg-gray-50 dark:bg-gray-900/30 rounded-lg">
                              <p className="text-xs text-gray-500 dark:text-gray-400 mb-1">💡 提示词：</p>
                              <p className="text-sm text-gray-700 dark:text-gray-300 line-clamp-2">{result.custom_prompt}</p>
                            </div>
                          )}
                        </div>
                        <div className="flex items-center gap-2 ml-4">
                          <Button 
                            size="sm" 
                            onClick={() => toggleFavorite(result)}
                            className={`px-4 py-2 rounded-full border-0 shadow-md flex items-center gap-2 ${
                              result.is_favorite 
                                ? 'bg-gradient-to-r from-red-500 to-pink-500 text-white'
                                : 'bg-gray-200 dark:bg-gray-700 text-gray-700 dark:text-gray-300 hover:bg-gray-300 dark:hover:bg-gray-600'
                            }`}
                          >
                            <Heart className={`w-4 h-4 ${result.is_favorite ? 'fill-current' : ''}`} />
                            <span>{result.is_favorite ? '已收藏' : '收藏'}</span>
                          </Button>
                          <Button
                            variant="text"
                            size="sm"
                            onClick={() => deleteInspiration(result.id)}
                            className="text-gray-400 hover:text-red-500 hover:bg-red-50 dark:hover:bg-red-900/30 rounded-lg p-2"
                          >
                            <Trash2 className="w-4 h-4" />
                          </Button>
                        </div>
                      </div>
                      <div className="bg-gray-50 dark:bg-gray-900/50 rounded-lg p-6 overflow-auto max-h-[600px]">
                        <div className="prose prose-sm dark:prose-invert max-w-none">
                          <ReactMarkdown
                            remarkPlugins={[remarkGfm]}
                            rehypePlugins={[rehypeHighlight]}
                          >
                            {result.content}
                          </ReactMarkdown>
                        </div>
                      </div>
                    </Card>
                  ))}
                </div>
              ) : (
                <div className="text-center py-16">
                  <div className="w-24 h-24 mx-auto mb-4 bg-gradient-to-br from-purple-100 to-pink-100 dark:from-purple-900/50 dark:to-pink-900/50 rounded-full flex items-center justify-center">
                    <Lightbulb className="w-12 h-12 text-purple-400" />
                  </div>
                  <h3 className="text-xl font-semibold text-gray-700 dark:text-gray-300 mb-2">准备好开始了吗？</h3>
                  <p className="text-gray-500 dark:text-gray-400 mb-6">选择AI配置，输入关键词或自定义提示词，点击生成按钮</p>
                  <div className="flex items-center justify-center gap-2 text-sm text-gray-400 dark:text-gray-500">
                    <span className="px-3 py-1 bg-purple-100 dark:bg-purple-900/30 rounded-full">例如：冒险</span>
                    <span className="px-3 py-1 bg-pink-100 dark:bg-pink-900/30 rounded-full">魔法</span>
                    <span className="px-3 py-1 bg-orange-100 dark:bg-orange-900/30 rounded-full">友情</span>
                  </div>
                </div>
              )}
            </div>
          </div>
        </main>
      </div>
    </div>
  );
}
