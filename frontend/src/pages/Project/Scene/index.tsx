/* eslint-disable @typescript-eslint/no-unused-vars */
/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import rehypeHighlight from 'rehype-highlight';
import 'highlight.js/styles/github-dark.css';
import { useSceneStore } from '@/stores/sceneStore';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';
import Loading from '@/components/common/Loading';
import { formatDate } from '@/utils/date';
import toast from '@/utils/toast';

/**
 * 场景管理页面
 */
export default function Scene() {
  const { projectId } = useParams<{ projectId: string }>();
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState<'list' | 'editor'>('list');
  const [searchTerm, setSearchTerm] = useState('');
  const [filterType, setFilterType] = useState('');

  const {
    scenes,
    currentScene,
    loading,
    error,
    fetchScenes,
    fetchScene,
    createScene,
    updateScene,
    deleteScene,
    setCurrentScene,
  } = useSceneStore();

  // 加载场景列表
  useEffect(() => {
    if (projectId) {
      fetchScenes(Number(projectId));
    }
  }, [projectId, fetchScenes]);

  // 显示错误
  useEffect(() => {
    if (error) {
      toast.error(error);
    }
  }, [error]);

  // 选择场景
  const handleSelect = async (id: number) => {
    try {
      await fetchScene(id);
      setActiveTab('editor');
    } catch (error) {
      toast.error('加载场景失败');
    }
  };

  // 创建新场景
  const handleCreate = () => {
    if (!projectId) return;

    // 创建一个临时的本地场景对象，不调用API
    const tempScene = {
      id: Date.now(), // 使用时间戳作为临时ID
      project_id: Number(projectId),
      name: '新场景',
      description: '',
      scene_type: '',
      created_at: new Date().toISOString(),
      updated_at: new Date().toISOString(),
    };

    setCurrentScene(tempScene);
    setActiveTab('editor');
  };

  // 删除场景
  const handleDelete = async (id: number) => {
    try {
      await deleteScene(id);
      toast.success('删除成功');
    } catch (error) {
      toast.error('删除失败');
    }
  };

  // AI生成场景
  const handleAIGenerate = () => {
    if (!projectId) return;
    navigate(`/project/${projectId}/generate/scene`);
  };

  // 过滤场景
  const filteredScenes = scenes.filter((scene) => {
    const matchesSearch = scene.name.toLowerCase().includes(searchTerm.toLowerCase());
    const matchesType = !filterType || scene.scene_type === filterType;
    return matchesSearch && matchesType;
  });

  // 获取场景类型列表
  const sceneTypes = Array.from(new Set(scenes.map((s) => s.scene_type).filter(Boolean)));

  if (loading) {
    return (
      <div className="flex items-center justify-center h-full">
        <Loading />
      </div>
    );
  }

  return (
    <div className="h-full flex flex-col bg-gradient-to-br from-slate-50 via-blue-50 to-purple-50 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900">
      {/* 头部操作栏 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200/50 dark:border-gray-700/50 bg-white/80 dark:bg-gray-800/80 backdrop-blur-md">
        <div className="flex items-center gap-3">
          <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg shadow-lg shadow-blue-500/25">
            <span className="text-2xl">🏞️</span>
          </div>
          <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-400 dark:to-purple-400 bg-clip-text text-transparent">
            场景管理
          </h1>
        </div>
        <div className="flex gap-2">
          <Button 
            variant="secondary" 
            onClick={handleAIGenerate}
            className="bg-gradient-to-r from-purple-100 to-pink-100 dark:from-purple-900/30 dark:to-pink-900/30 text-purple-700 dark:text-purple-300 hover:from-purple-200 hover:to-pink-200 dark:hover:from-purple-800/40 dark:hover:to-pink-800/40"
          >
            🤖 AI生成
          </Button>
          <Button 
            onClick={handleCreate}
            className="bg-gradient-to-r from-blue-500 to-purple-500 hover:from-blue-600 hover:to-purple-600 shadow-lg shadow-blue-500/25"
          >
            新建场景
          </Button>
        </div>
      </div>

      {/* 搜索和筛选栏 */}
      <div className="px-6 py-4 border-b border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-900 flex gap-4">
        <input
          type="text"
          className="flex-1 max-w-md px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white"
          placeholder="搜索场景名称..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
        />
        <select
          className="px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white"
          value={filterType}
          onChange={(e) => setFilterType(e.target.value)}
        >
          <option value="">所有类型</option>
          {sceneTypes.map((type) => (
            <option key={type} value={type}>
              {type}
            </option>
          ))}
        </select>
      </div>

      {/* 内容区域 */}
      <div className="flex-1 overflow-auto p-6">
        {activeTab === 'list' && (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {filteredScenes.map((scene) => (
              <Card
                key={scene.id}
                className="group cursor-pointer bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-lg hover:shadow-2xl hover:shadow-blue-500/25 transition-all duration-300 transform hover:-translate-y-1 hover:scale-[1.02]"
                onClick={() => handleSelect(scene.id)}
              >
                <div className="p-6">
                  <div className="flex justify-between items-start mb-4">
                    <div className="flex-1 min-w-0">
                      <div className="flex items-center gap-3 mb-3">
                        <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg shadow-md group-hover:shadow-lg transition-shadow flex-shrink-0">
                          <span className="text-2xl">🏞️</span>
                        </div>
                        <h3 className="text-lg font-bold text-gray-900 dark:text-white truncate flex-1">
                          {scene.name}
                        </h3>
                      </div>
                      {scene.scene_type && (
                        <span className="inline-flex items-center gap-1.5 px-3 py-1 text-xs font-semibold text-white bg-gradient-to-r from-blue-500 to-cyan-500 rounded-full shadow-md">
                          {scene.scene_type}
                        </span>
                      )}
                    </div>
                    <Button
                      variant="danger"
                      size="sm"
                      onClick={(e) => {
                        e.stopPropagation();
                        handleDelete(scene.id);
                      }}
                    >
                      删除
                    </Button>
                  </div>
                  {scene.description && (
                    <div className="p-3 bg-gradient-to-br from-blue-50 to-purple-50 dark:from-blue-900/20 dark:to-purple-900/20 rounded-lg mb-3">
                      <p className="text-sm text-gray-700 dark:text-gray-300 line-clamp-3">
                        {scene.description}
                      </p>
                    </div>
                  )}
                  <div className="mt-4 pt-4 border-t border-gray-200/50 dark:border-gray-700/50">
                    <p className="text-xs text-gray-500 dark:text-gray-400">
                      创建时间：{formatDate(scene.created_at)}
                    </p>
                  </div>
                </div>
              </Card>
            ))}
            {filteredScenes.length === 0 && (
              <div className="col-span-full text-center py-20 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm rounded-xl border-2 border-dashed border-gray-200/50 dark:border-gray-700/50">
                <div className="relative inline-block mb-6">
                  <div className="absolute inset-0 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full blur-2xl opacity-20 animate-pulse"></div>
                  <div className="relative bg-gradient-to-br from-blue-100 to-purple-100 dark:from-blue-900/30 dark:to-purple-900/30 rounded-full p-8">
                    <span className="text-6xl">🏞️</span>
                  </div>
                </div>
                <p className="text-gray-500 dark:text-gray-400 mb-2 text-lg">
                  {searchTerm ? '未找到匹配的场景' : '暂无场景'}
                </p>
                <p className="text-sm text-gray-400 dark:text-gray-500">
                  {searchTerm ? '尝试其他关键词' : '点击上方按钮创建第一个场景'}
                </p>
              </div>
            )}
          </div>
        )}

        {activeTab === 'editor' && currentScene && (
          <SceneEditor
            scene={currentScene}
            isNew={!scenes.find(s => s.id === currentScene.id)}
            onUpdate={async (data) => {
              try {
                // 如果是新建的场景（临时ID），先调用创建API
                if (!scenes.find(s => s.id === currentScene.id)) {
                  const newScene = await createScene(Number(projectId), data);
                  setCurrentScene(newScene);
                } else {
                  // 否则调用更新API
                  await updateScene(currentScene.id, data);
                }
                toast.success('保存成功');
                // 保存成功后自动返回列表
                setActiveTab('list');
                setCurrentScene(null);
                // 重新加载列表以获取最新数据
                fetchScenes(Number(projectId));
              } catch (error) {
                toast.error('保存失败');
              }
            }}
            onBack={() => {
              setActiveTab('list');
              setCurrentScene(null);
            }}
          />
        )}
      </div>
    </div>
  );
}

/**
 * 场景编辑器组件
 */
interface SceneEditorProps {
  scene: any;
  isNew: boolean;
  onUpdate: (data: any) => void;
  onBack: () => void;
}

function SceneEditor({ scene, isNew, onUpdate, onBack }: SceneEditorProps) {
  const [formData, setFormData] = useState(scene);
  const [splitRatio, setSplitRatio] = useState(60); // 左侧编辑器占比
  const [isDragging, setIsDragging] = useState(false);
  const [isEditing, setIsEditing] = useState(isNew); // 是否处于编辑模式

  const handleChange = (field: string, value: any) => {
    setFormData({ ...formData, [field]: value });
  };

  const handleSave = async () => {
    await onUpdate(formData);
    setIsEditing(false); // 保存后切换到查看模式
  };

  const handleEdit = () => {
    setIsEditing(true);
  };

  // 拖拽分隔条处理
  const handleMouseDown = () => {
    setIsDragging(true);
  };

  useEffect(() => {
    const handleMouseMove = (e: MouseEvent) => {
      if (!isDragging) return;
      const container = document.getElementById('split-container');
      if (!container) return;
      const containerRect = container.getBoundingClientRect();
      const newLeftRatio = ((e.clientX - containerRect.left) / containerRect.width) * 100;
      // 限制在30%-70%之间
      setSplitRatio(Math.max(30, Math.min(70, newLeftRatio)));
    };

    const handleMouseUp = () => {
      setIsDragging(false);
    };

    if (isDragging) {
      document.addEventListener('mousemove', handleMouseMove);
      document.addEventListener('mouseup', handleMouseUp);
    }

    return () => {
      document.removeEventListener('mousemove', handleMouseMove);
      document.removeEventListener('mouseup', handleMouseUp);
    };
  }, [isDragging]);

  // 计算字数统计
  const calculateStats = (text: string | undefined) => {
    if (!text) return { chars: 0, chinese: 0, english: 0 };
    
    const chars = text.length;
    const chinese = (text.match(/[\u4e00-\u9fa5\u3000-\u303f\uff00-\uffef]/g) || []).length;
    const english = (text.match(/[a-zA-Z]+/g) || []).length;
    
    return { chars, chinese, english };
  };

  const stats = calculateStats(formData.description);

  return (
    <div className="h-full flex flex-col bg-white dark:bg-gray-800 rounded-lg shadow-lg">
      {/* 头部 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200 dark:border-gray-700 flex-shrink-0">
        <Button variant="text" onClick={onBack} className="text-gray-600 dark:text-gray-300 hover:text-gray-900 dark:hover:text-white">
          ← 返回列表
        </Button>
        {!isEditing && !isNew && (
          <Button onClick={handleEdit} size="sm">编辑</Button>
        )}
        {isEditing && (
          <Button onClick={handleSave} size="sm">
            {isNew ? '创建并保存' : '保存'}
          </Button>
        )}
      </div>

      {/* 紧凑的表单区域 */}
      <div className="px-6 py-4 border-b border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-900 flex-shrink-0">
        <div className="flex gap-4">
          <div className="flex-1">
            <label className="block text-xs font-medium text-gray-700 dark:text-gray-300 mb-1">
              场景名称 <span className="text-red-500">*</span>
            </label>
            <input
              type="text"
              className={`w-full px-3 py-1.5 text-sm border border-gray-300 dark:border-gray-600 rounded focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white ${!isEditing ? 'bg-gray-100 dark:bg-gray-800 cursor-not-allowed' : ''}`}
              value={formData.name}
              onChange={(e) => handleChange('name', e.target.value)}
              placeholder="请输入场景名称"
              disabled={!isEditing}
            />
          </div>
          <div className="flex-1">
            <label className="block text-xs font-medium text-gray-700 dark:text-gray-300 mb-1">
              场景类型
            </label>
            <input
              type="text"
              className={`w-full px-3 py-1.5 text-sm border border-gray-300 dark:border-gray-600 rounded focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white ${!isEditing ? 'bg-gray-100 dark:bg-gray-800 cursor-not-allowed' : ''}`}
              value={formData.scene_type}
              onChange={(e) => handleChange('scene_type', e.target.value)}
              placeholder="例如：室内、室外、战斗、对话等"
              disabled={!isEditing}
            />
          </div>
        </div>
      </div>

      {/* 其他信息 */}
      {isEditing && (
        <div className="px-6 py-3 border-b border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 flex-shrink-0">
          <label className="block text-xs font-medium text-gray-700 dark:text-gray-300 mb-1">
            其他信息
          </label>
          <textarea
            className="w-full px-3 py-2 text-sm border border-gray-300 dark:border-gray-600 rounded focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white resize-none"
            value={formData.others || ''}
            onChange={(e) => handleChange('others', e.target.value)}
            placeholder="其他补充信息（AI生成时无法归类到其他字段的内容会放在这里）..."
            rows={2}
          />
        </div>
      )}

      {/* 内容区域 */}
      <div className="flex-1 overflow-hidden min-h-[600px]">
        {/* 编辑模式:左右分栏 */}
        {isEditing && (
          <div className="flex border border-gray-300 dark:border-gray-600 rounded-lg overflow-hidden flex-1 min-h-[550px]" id="split-container">
            {/* 左侧编辑器 */}
            <div
              className="flex flex-col bg-white dark:bg-gray-900 flex-shrink-0"
              style={{ width: `${splitRatio}%` }}
            >
              <div className="px-4 py-2 bg-gray-50 dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700 flex justify-between items-center flex-shrink-0">
                <span className="text-sm font-medium text-gray-700 dark:text-gray-300">编辑</span>
                <span className="text-xs text-gray-500 dark:text-gray-400">
                  字符: {stats.chars} | 中文: {stats.chinese} | 英文: {stats.english}
                </span>
              </div>
              <textarea
                className="flex-1 w-full p-4 resize-none focus:outline-none font-mono text-sm leading-relaxed dark:bg-gray-900 dark:text-white"
                value={formData.description || ''}
                onChange={(e) => handleChange('description', e.target.value)}
                placeholder="详细描述场景的环境、氛围、细节等...支持Markdown格式"
              />
            </div>

            {/* 可拖拽分隔条 */}
            <div
              className="w-1 bg-gray-200 dark:bg-gray-700 cursor-col-resize hover:bg-blue-400 dark:hover:bg-blue-600 transition-colors flex items-center justify-center flex-shrink-0"
              onMouseDown={handleMouseDown}
            >
              <div className="w-0.5 h-8 bg-gray-400 dark:bg-gray-500 rounded" />
            </div>

            {/* 右侧预览 */}
            <div
              className="flex flex-col bg-white dark:bg-gray-800 overflow-auto flex-shrink-0"
              style={{ width: `${100 - splitRatio}%` }}
            >
              <div className="px-4 py-2 bg-gray-50 dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700 flex-shrink-0">
                <span className="text-sm font-medium text-gray-700 dark:text-gray-300">预览</span>
              </div>
              <div className="flex-1 p-4 overflow-auto prose prose-sm dark:prose-invert max-w-none">
                {formData.description ? (
                  <ReactMarkdown
                    remarkPlugins={[remarkGfm]}
                    rehypePlugins={[rehypeHighlight]}
                  >
                    {formData.description}
                  </ReactMarkdown>
                ) : (
                  <div className="text-gray-400 dark:text-gray-500 text-sm">
                    输入内容后将在此处显示预览...
                  </div>
                )}
              </div>
            </div>
          </div>
        )}

        {/* 查看模式:只显示预览 */}
        {!isEditing && (
          <div className="flex-1 p-6 overflow-auto space-y-6">
            {/* 场景描述 */}
            <div className="prose prose-lg dark:prose-invert max-w-none">
              {formData.description ? (
                <ReactMarkdown
                  remarkPlugins={[remarkGfm]}
                  rehypePlugins={[rehypeHighlight]}
                >
                  {formData.description}
                </ReactMarkdown>
              ) : (
                <div className="text-gray-400 dark:text-gray-500 text-center py-16">
                  暂无描述，点击右上角"编辑"按钮添加内容
                </div>
              )}
            </div>

            {/* 其他信息 */}
            {formData.others && (
              <div className="p-4 bg-gray-50 dark:bg-gray-900 rounded-lg border border-gray-200 dark:border-gray-700">
                <h4 className="text-sm font-medium text-gray-700 dark:text-gray-300 mb-3">其他信息</h4>
                <div className="prose prose-sm dark:prose-invert max-w-none">
                  <ReactMarkdown
                    remarkPlugins={[remarkGfm]}
                    rehypePlugins={[rehypeHighlight]}
                  >
                    {formData.others}
                  </ReactMarkdown>
                </div>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}