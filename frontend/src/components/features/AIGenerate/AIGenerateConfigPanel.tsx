/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState, useEffect } from 'react';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';
import Loading from '@/components/common/Loading';
import toast from '@/utils/toast';
import aiService from '@/services/aiService';

/**
 * AI生成器配置面板组件
 * 用于选择AI配置、模型和输入自定义提示词
 */
interface AIGenerateConfigPanelProps {
  /** 生成类型 */
  generateType: 'worldview' | 'character' | 'scene' | 'outline' | 'detailed-outline' | 'chapter';
  /** 项目ID */
  projectId: number;
  /** 额外参数（如章节号等） */
  extraParams?: Record<string, any>;
  /** 生成回调函数 */
  onGenerate: (result: any) => void;
  /** 是否正在生成 */
  isGenerating?: boolean;
  /** 设置生成状态 */
  setIsGenerating?: (loading: boolean) => void;
}

export default function AIGenerateConfigPanel({
  generateType,
  projectId,
  extraParams = {},
  onGenerate,
  isGenerating = false,
  setIsGenerating,
}: AIGenerateConfigPanelProps) {
  const [apiConfigs, setApiConfigs] = useState<any[]>([]);
  const [selectedApiConfigId, setSelectedApiConfigId] = useState<number | null>(null);
  const [selectedModel, setSelectedModel] = useState<string>('gpt-3.5-turbo');
  const [models, setModels] = useState<Array<{ id: string; name: string; description?: string }>>([]);
  const [customPrompt, setCustomPrompt] = useState('');
  const [loadingConfigs, setLoadingConfigs] = useState(false);

  // 生成类型对应的显示名称
  const typeNames = {
    'worldview': '世界观',
    'character': '角色',
    'scene': '场景',
    'outline': '大纲',
    'detailed-outline': '细纲',
    'chapter': '章节',
  };

  // 加载AI配置列表
  useEffect(() => {
    loadApiConfigs();
  }, []);

  // 加载模型列表
  useEffect(() => {
    if (selectedApiConfigId) {
      loadModels(selectedApiConfigId);
    }
  }, [selectedApiConfigId]);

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

  const handleGenerate = async () => {
    if (!selectedApiConfigId) {
      toast.error('请选择AI配置');
      return;
    }

    if (setIsGenerating) {
      setIsGenerating(true);
    }

    try {
      let result;
      switch (generateType) {
        case 'worldview':
          result = await aiService.generateWorldview(projectId, {
            api_config_id: selectedApiConfigId,
            model_name: selectedModel,
            custom_prompt: customPrompt || undefined,
          });
          break;
        case 'character':
          result = await aiService.generateCharacter(projectId, {
            api_config_id: selectedApiConfigId,
            model_name: selectedModel,
            custom_prompt: customPrompt || undefined,
          });
          break;
        case 'scene':
          result = await aiService.generateScene(projectId, {
            api_config_id: selectedApiConfigId,
            model_name: selectedModel,
            custom_prompt: customPrompt || undefined,
          });
          break;
        case 'outline':
          result = await aiService.generateOutline(projectId, {
            api_config_id: selectedApiConfigId,
            model_name: selectedModel,
            custom_prompt: customPrompt || undefined,
          });
          break;
        case 'detailed-outline':
          result = await aiService.generateDetailedOutline(projectId, {
            api_config_id: selectedApiConfigId,
            model_name: selectedModel,
            custom_prompt: customPrompt || undefined,
            chapter_count: extraParams.chapter_count,
          });
          break;
        case 'chapter':
          // 章节生成使用流式接口，返回的是纯文本内容
          result = { data: { content: '' } };
          await aiService.generateChapter(projectId, {
            api_config_id: selectedApiConfigId,
            model_name: selectedModel,
            custom_prompt: customPrompt || undefined,
            chapter_number: extraParams.chapter_number,
          }, (chunk) => {
            result.data.content += chunk;
          }, () => {}, () => {});
          break;
        default:
          throw new Error('未知生成类型');
      }

      onGenerate(result);
      toast.success('生成成功');
    } catch (error) {
      toast.error('生成失败');
      console.error('生成失败:', error);
    } finally {
      if (setIsGenerating) {
        setIsGenerating(false);
      }
    }
  };

  return (
    <Card className="p-6">
      <h2 className="text-xl font-bold text-gray-900 dark:text-white mb-6">
        AI{typeNames[generateType]}生成器
      </h2>

      <div className="space-y-4">
        {/* AI配置选择 */}
        <div>
          <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            AI配置 <span className="text-red-500">*</span>
          </label>
          {loadingConfigs ? (
            <Loading />
          ) : (
            <select
              className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white"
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

        {/* 模型选择 */}
        <div>
          <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            模型 <span className="text-red-500">*</span>
          </label>
          <select
            className="w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white"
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

        {/* 自定义提示词 */}
        <div>
          <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
            自定义提示词（可选）
          </label>
          <textarea
            className="w-full h-32 px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg resize-none focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white"
            value={customPrompt}
            onChange={(e) => setCustomPrompt(e.target.value)}
            placeholder={`请输入生成${typeNames[generateType]}的额外要求或具体描述...`}
          />
          <p className="text-xs text-gray-500 dark:text-gray-400 mt-1">
            留空则使用默认提示词
          </p>
        </div>

        {/* 生成按钮 */}
        <Button
          onClick={handleGenerate}
          disabled={isGenerating || !selectedApiConfigId}
          className="w-full"
        >
          {isGenerating ? <Loading /> : `开始生成${typeNames[generateType]}`}
        </Button>
      </div>
    </Card>
  );
}