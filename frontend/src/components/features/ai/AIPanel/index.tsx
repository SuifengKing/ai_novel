import React, { useState } from 'react';
import { Button } from '@/components/common/Button';
import { Sparkles, Wand2, Lightbulb, AlertCircle } from 'lucide-react';
import toast from '@/utils/toast';
import { aiGeneratorService } from '@/services/aiGeneratorService';
import { useAIAPIConfigStore } from '@/stores/aiAPIConfigStore';

/**
 * AI辅助面板组件
 */
export const AIPanel: React.FC<{ projectId: number; activePage: string }> = ({ projectId, activePage }) => {
  const [isGenerating, setIsGenerating] = useState(false);
  const { apiConfigs, fetchAPIConfigs } = useAIAPIConfigStore();

  // 加载AI配置
  React.useEffect(() => {
    fetchAPIConfigs();
  }, [fetchAPIConfigs]);

  // 获取启用的API配置
  const getEnabledConfig = () => {
    return apiConfigs.find(config => config.is_enabled);
  };

  // 处理AI生成
  const handleGenerate = async () => {
    const config = getEnabledConfig();
    if (!config) {
      toast.error('请先在设置中配置并启用AI API');
      return;
    }

    setIsGenerating(true);
    try {
      switch (activePage) {
        case 'worldview':
          const worldview = await aiGeneratorService.generateWorldview(projectId, config.id);
          toast.success('世界观生成成功！');
          console.log('生成的世界观:', worldview);
          // TODO: 将生成的内容填充到编辑器
          break;
        case 'character':
          const character = await aiGeneratorService.generateCharacter(projectId, config.id);
          toast.success('角色生成成功！');
          console.log('生成的角色:', character);
          // TODO: 将生成的内容填充到编辑器
          break;
        case 'outline':
          const outline = await aiGeneratorService.generateOutline(projectId, config.id);
          toast.success('大纲生成成功！');
          console.log('生成的大纲:', outline);
          // TODO: 将生成的内容填充到编辑器
          break;
        case 'detailed-outline':
          // 细纲需要先选择大纲
          toast.info('请先选择要生成细纲的大纲');
          break;
        case 'chapter':
          // 章节需要先选择细纲
          toast.info('请先选择要生成章节的细纲');
          break;
        default:
          toast.info('当前页面不支持AI生成功能');
      }
    } catch (error: any) {
      console.error('生成失败:', error);
      toast.error(`生成失败: ${error.message || '未知错误'}`);
    } finally {
      setIsGenerating(false);
    }
  };

  // 处理AI润色
  const handlePolish = async () => {
    const config = getEnabledConfig();
    if (!config) {
      toast.error('请先在设置中配置并启用AI API');
      return;
    }

    setIsGenerating(true);
    try {
      // TODO: 获取当前编辑器内容
      // const content = '待润色的内容'; // 这里应该从编辑器获取实际内容

      // 调用润色API（需要后端实现）
      toast.info('AI润色功能开发中...');
      // const polished = await aiGeneratorService.polish(content, 'standard');
      // toast.success('润色成功！');
      // console.log('润色后的内容:', polished);
    } catch (error: any) {
      console.error('润色失败:', error);
      toast.error(`润色失败: ${error.message || '未知错误'}`);
    } finally {
      setIsGenerating(false);
    }
  };

  // 处理AI建议
  const handleSuggest = async () => {
    const config = getEnabledConfig();
    if (!config) {
      toast.error('请先在设置中配置并启用AI API');
      return;
    }

    setIsGenerating(true);
    try {
      // TODO: 根据当前内容生成建议
      const suggestions = await aiGeneratorService.generateInspiration(
        config.id,
        `请为这个${activePage}提供改进建议`,
        3
      );
      toast.success('建议生成成功！');
      console.log('生成的建议:', suggestions);
      // TODO: 显示建议列表
    } catch (error: any) {
      console.error('获取建议失败:', error);
      toast.error(`获取建议失败: ${error.message || '未知错误'}`);
    } finally {
      setIsGenerating(false);
    }
  };

  // 根据当前页面显示不同的提示
  const getPageHint = () => {
    switch (activePage) {
      case 'worldview':
        return 'AI可以根据项目信息自动生成完整的世界观设定，包括时代背景、地理环境、社会结构等。';
      case 'character':
        return 'AI可以根据世界观和故事需求创建丰满立体的角色档案，包括外貌、性格、背景等。';
      case 'scene':
        return 'AI可以根据故事情节生成详细的场景描述，包括环境、氛围、细节等。';
      case 'outline':
        return 'AI可以根据项目信息、世界观和角色生成完整的故事大纲。';
      case 'detailed-outline':
        return 'AI可以根据大纲为每一章生成详细的细纲，包括场景设置、情节发展等。';
      case 'chapter':
        return 'AI可以根据细纲和前文内容撰写完整的章节内容，支持流式输出。';
      default:
        return '点击上方按钮可以使用AI功能辅助您的创作。AI会根据当前上下文提供智能建议。';
    }
  };

  return (
    <div className="w-80 bg-white border-l border-gray-200 dark:border-gray-700 dark:bg-gray-800 p-6">
      <h3 className="text-lg font-semibold text-gray-900 dark:text-white mb-4 flex items-center gap-2">
        <Sparkles className="w-5 h-5 text-blue-500" />
        AI 辅助
      </h3>
      <div className="space-y-4">
        <Button
          variant="primary"
          fullWidth
          icon={<Wand2 className="w-4 h-4" />}
          onClick={handleGenerate}
          disabled={isGenerating}
        >
          {isGenerating ? '生成中...' : 'AI 生成'}
        </Button>
        <Button
          variant="secondary"
          fullWidth
          icon={<Sparkles className="w-4 h-4" />}
          onClick={handlePolish}
          disabled={isGenerating}
        >
          AI 润色
        </Button>
        <Button
          variant="ghost"
          fullWidth
          icon={<Lightbulb className="w-4 h-4" />}
          onClick={handleSuggest}
          disabled={isGenerating}
        >
          AI 建议
        </Button>
      </div>

      {/* AI使用提示 */}
      <div className="mt-8 p-4 bg-blue-50 dark:bg-blue-900/20 rounded-lg border border-blue-100 dark:border-blue-800">
        <h4 className="text-sm font-semibold text-blue-900 dark:text-blue-300 mb-2 flex items-center gap-2">
          <Lightbulb className="w-4 h-4" />
          使用提示
        </h4>
        <p className="text-sm text-blue-700 dark:text-blue-300 leading-relaxed">
          {getPageHint()}
        </p>
      </div>

      {/* AI配置提示 */}
      <div className="mt-4 p-4 bg-gray-50 dark:bg-gray-700/50 rounded-lg border border-gray-200 dark:border-gray-600">
        <h4 className="text-sm font-semibold text-gray-900 dark:text-gray-200 mb-2 flex items-center gap-2">
          <AlertCircle className="w-4 h-4" />
          配置说明
        </h4>
        <p className="text-sm text-gray-600 dark:text-gray-400 leading-relaxed">
          {getEnabledConfig() ? (
            <span className="text-green-600 dark:text-green-400">✓ AI API已配置并启用</span>
          ) : (
            <span className="text-amber-600 dark:text-amber-400">⚠ 请先在项目设置中配置AI API密钥</span>
          )}
        </p>
      </div>
    </div>
  );
};

export default AIPanel;