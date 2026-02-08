/* eslint-disable @typescript-eslint/no-unused-vars */
import { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import rehypeHighlight from 'rehype-highlight';
import { useCharacterStore } from '@/stores/characterStore';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';
import Loading from '@/components/common/Loading';
import { formatDate } from '@/utils/date';
import toast from '@/utils/toast';

/**
 * 角色管理页面
 */
export default function Character() {
  const { projectId } = useParams<{ projectId: string }>();
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState<'list' | 'editor'>('list');
  const [searchTerm, setSearchTerm] = useState('');

  const {
    characters,
    currentCharacter,
    loading,
    error,
    fetchCharacters,
    fetchCharacter,
    createCharacter,
    updateCharacter,
    deleteCharacter,
    setCurrentCharacter,
  } = useCharacterStore();

  // 加载角色列表
  useEffect(() => {
    if (projectId) {
      fetchCharacters(Number(projectId));
    }
  }, [projectId, fetchCharacters]);

  // 显示错误
  useEffect(() => {
    if (error) {
      toast.error(error);
    }
  }, [error]);

  // 选择角色
  const handleSelect = async (id: number) => {
    try {
      await fetchCharacter(id);
      setActiveTab('editor');
    } catch (error) {
      toast.error('加载角色失败');
    }
  };

  // 创建新角色
  const handleCreate = () => {
    if (!projectId) return;

    // 创建一个临时的本地角色对象，不调用API
    const tempCharacter = {
      id: Date.now(), // 使用时间戳作为临时ID
      project_id: Number(projectId),
      name: '新角色',
      age: undefined,
      appearance: '',
      personality: '',
      background_story: '',
      abilities: '',
      growth_arc: '',
      relationships: undefined,
      created_at: new Date().toISOString(),
      updated_at: new Date().toISOString(),
    };

    setCurrentCharacter(tempCharacter);
    setActiveTab('editor');
  };

  // 删除角色
  const handleDelete = async (id: number) => {
    try {
      await deleteCharacter(id);
      toast.success('删除成功');
    } catch (error) {
      toast.error('删除失败');
    }
  };

  // AI生成角色
  const handleAIGenerate = () => {
    if (!projectId) return;
    navigate(`/project/${projectId}/generate/character`);
  };

  // 过滤角色
  const filteredCharacters = characters.filter((char) =>
    char.name.toLowerCase().includes(searchTerm.toLowerCase())
  );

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
            <span className="text-2xl">👥</span>
          </div>
          <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-400 dark:to-purple-400 bg-clip-text text-transparent">
            角色管理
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
            新建角色
          </Button>
        </div>
      </div>

      {/* 搜索栏 */}
      <div className="px-6 py-4 border-b border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-900">
        <input
          type="text"
          className="w-full max-w-md px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white"
          placeholder="搜索角色名称..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
        />
      </div>

      {/* 内容区域 */}
      <div className="flex-1 overflow-auto p-6">
        {activeTab === 'list' && (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {filteredCharacters.map((character) => (
              <Card
                key={character.id}
                className="group cursor-pointer bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-lg hover:shadow-2xl hover:shadow-blue-500/25 transition-all duration-300 transform hover:-translate-y-1 hover:scale-[1.02]"
                onClick={() => handleSelect(character.id)}
              >
                <div className="p-6">
                  <div className="flex justify-between items-start mb-4">
                    <div className="flex-1 min-w-0">
                      <div className="flex items-center gap-3 mb-3">
                        <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-500 rounded-lg shadow-md group-hover:shadow-lg transition-shadow flex-shrink-0">
                          <span className="text-2xl">👤</span>
                        </div>
                        <h3 className="text-lg font-bold text-gray-900 dark:text-white truncate flex-1">
                          {character.name}
                        </h3>
                      </div>
                      {character.age && (
                        <span className="inline-flex items-center gap-1.5 px-3 py-1 text-xs font-semibold text-white bg-gradient-to-r from-blue-500 to-cyan-500 rounded-full shadow-md">
                          {character.age}岁
                        </span>
                      )}
                    </div>
                    <Button
                      variant="danger"
                      size="sm"
                      onClick={(e) => {
                        e.stopPropagation();
                        handleDelete(character.id);
                      }}
                    >
                      删除
                    </Button>
                  </div>
                  <div className="space-y-3">
                    {character.appearance && (
                      <div className="p-3 bg-gradient-to-br from-blue-50 to-purple-50 dark:from-blue-900/20 dark:to-purple-900/20 rounded-lg">
                        <p className="text-xs font-semibold text-gray-600 dark:text-gray-400 mb-1">外貌</p>
                        <p className="text-sm text-gray-700 dark:text-gray-300 line-clamp-2">
                          {character.appearance}
                        </p>
                      </div>
                    )}
                    {character.personality && (
                      <div className="p-3 bg-gradient-to-br from-purple-50 to-pink-50 dark:from-purple-900/20 dark:to-pink-900/20 rounded-lg">
                        <p className="text-xs font-semibold text-gray-600 dark:text-gray-400 mb-1">性格</p>
                        <p className="text-sm text-gray-700 dark:text-gray-300 line-clamp-2">
                          {character.personality}
                        </p>
                      </div>
                    )}
                  </div>
                  <div className="mt-4 pt-4 border-t border-gray-200/50 dark:border-gray-700/50">
                    <p className="text-xs text-gray-500 dark:text-gray-400">
                      创建时间：{formatDate(character.created_at)}
                    </p>
                  </div>
                </div>
              </Card>
            ))}
            {filteredCharacters.length === 0 && (
              <div className="col-span-full text-center py-20 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm rounded-xl border-2 border-dashed border-gray-200/50 dark:border-gray-700/50">
                <div className="relative inline-block mb-6">
                  <div className="absolute inset-0 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full blur-2xl opacity-20 animate-pulse"></div>
                  <div className="relative bg-gradient-to-br from-blue-100 to-purple-100 dark:from-blue-900/30 dark:to-purple-900/30 rounded-full p-8">
                    <span className="text-6xl">👥</span>
                  </div>
                </div>
                <p className="text-gray-500 dark:text-gray-400 mb-2 text-lg">
                  {searchTerm ? '未找到匹配的角色' : '暂无角色'}
                </p>
                <p className="text-sm text-gray-400 dark:text-gray-500">
                  {searchTerm ? '尝试其他关键词' : '点击上方按钮创建第一个角色'}
                </p>
              </div>
            )}
          </div>
        )}

        {activeTab === 'editor' && currentCharacter && (
          <CharacterEditor
            character={currentCharacter}
            isNew={!characters.find(c => c.id === currentCharacter.id)}
            onUpdate={async (data) => {
              try {
                // 如果是新建的角色（临时ID），先调用创建API
                if (!characters.find(c => c.id === currentCharacter.id)) {
                  const newCharacter = await createCharacter(Number(projectId), data);
                  setCurrentCharacter(newCharacter);
                } else {
                  // 否则调用更新API
                  await updateCharacter(currentCharacter.id, data);
                }
                toast.success('保存成功');
                // 保存成功后自动返回列表
                setActiveTab('list');
                setCurrentCharacter(null);
                // 重新加载列表以获取最新数据
                fetchCharacters(Number(projectId));
              } catch (error) {
                toast.error('保存失败');
              }
            }}
            onBack={() => {
              setActiveTab('list');
              setCurrentCharacter(null);
            }}
          />
        )}
      </div>
    </div>
  );
}

/**
 * 角色编辑器组件
 */
interface CharacterEditorProps {
  character: any;
  isNew: boolean;
  onUpdate: (data: any) => void;
  onBack: () => void;
}

function CharacterEditor({ character, isNew, onUpdate, onBack }: CharacterEditorProps) {
  const [formData, setFormData] = useState(character);
  const [isEditing, setIsEditing] = useState(isNew);

  const handleChange = (field: string, value: any) => {
    setFormData({ ...formData, [field]: value });
  };

  const handleSave = async () => {
    await onUpdate(formData);
    setIsEditing(false);
  };

  const handleEdit = () => {
    setIsEditing(true);
  };

  return (
    <div className="h-full flex flex-col bg-white dark:bg-gray-800 rounded-lg shadow-lg">
      {/* 头部 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200 dark:border-gray-700">
        <Button variant="text" onClick={onBack} className="text-gray-600 dark:text-gray-300 hover:text-gray-900 dark:hover:text-white">
          ← 返回列表
        </Button>
        <div className="flex gap-2">
          {!isEditing && !isNew && (
            <Button onClick={handleEdit}>编辑</Button>
          )}
          {isEditing && (
            <Button onClick={handleSave}>
              {isNew ? '创建并保存' : '保存'}
            </Button>
          )}
        </div>
      </div>

      {/* 表单 */}
      <div className="flex-1 overflow-auto p-6">
        <div className="max-w-4xl mx-auto space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                角色名称 <span className="text-red-500">*</span>
              </label>
              <input
                type="text"
                className={`w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white ${!isEditing ? 'bg-gray-100 dark:bg-gray-800 cursor-not-allowed' : ''}`}
                value={formData.name}
                onChange={(e) => handleChange('name', e.target.value)}
                placeholder="请输入角色名称"
                disabled={!isEditing}
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
                年龄
              </label>
              <input
                type="number"
                className={`w-full px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white ${!isEditing ? 'bg-gray-100 dark:bg-gray-800 cursor-not-allowed' : ''}`}
                value={formData.age || ''}
                onChange={(e) => handleChange('age', e.target.value ? Number(e.target.value) : undefined)}
                placeholder="请输入年龄"
                disabled={!isEditing}
              />
            </div>
          </div>

          {/* 外貌描述 */}
          <div>
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              外貌描述
            </label>
            {isEditing ? (
              <textarea
                className="w-full h-32 px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg resize-none focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white"
                value={formData.appearance}
                onChange={(e) => handleChange('appearance', e.target.value)}
                placeholder="描述角色的外貌特征，如身高、体型、衣着等..."
              />
            ) : (
              <div className="p-4 bg-gray-50 dark:bg-gray-900 rounded-lg border border-gray-200 dark:border-gray-700">
                <div className="prose prose-sm dark:prose-invert max-w-none">
                  {formData.appearance ? (
                    <ReactMarkdown remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeHighlight]}>
                      {formData.appearance}
                    </ReactMarkdown>
                  ) : (
                    <p className="text-gray-400 dark:text-gray-500">暂无描述</p>
                  )}
                </div>
              </div>
            )}
          </div>

          {/* 性格特点 */}
          <div>
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              性格特点
            </label>
            {isEditing ? (
              <textarea
                className="w-full h-32 px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg resize-none focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white"
                value={formData.personality}
                onChange={(e) => handleChange('personality', e.target.value)}
                placeholder="描述角色的性格特点，如开朗、内向、勇敢等..."
              />
            ) : (
              <div className="p-4 bg-gray-50 dark:bg-gray-900 rounded-lg border border-gray-200 dark:border-gray-700">
                <div className="prose prose-sm dark:prose-invert max-w-none">
                  {formData.personality ? (
                    <ReactMarkdown remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeHighlight]}>
                      {formData.personality}
                    </ReactMarkdown>
                  ) : (
                    <p className="text-gray-400 dark:text-gray-500">暂无描述</p>
                  )}
                </div>
              </div>
            )}
          </div>

          {/* 背景故事 */}
          <div>
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              背景故事
            </label>
            {isEditing ? (
              <textarea
                className="w-full h-48 px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg resize-none focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white"
                value={formData.background_story}
                onChange={(e) => handleChange('background_story', e.target.value)}
                placeholder="描述角色的背景故事，如出身、经历、遭遇等..."
              />
            ) : (
              <div className="p-4 bg-gray-50 dark:bg-gray-900 rounded-lg border border-gray-200 dark:border-gray-700">
                <div className="prose prose-sm dark:prose-invert max-w-none">
                  {formData.background_story ? (
                    <ReactMarkdown remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeHighlight]}>
                      {formData.background_story}
                    </ReactMarkdown>
                  ) : (
                    <p className="text-gray-400 dark:text-gray-500">暂无描述</p>
                  )}
                </div>
              </div>
            )}
          </div>

          {/* 能力/技能 */}
          <div>
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              能力/技能
            </label>
            {isEditing ? (
              <textarea
                className="w-full h-32 px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg resize-none focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white"
                value={formData.abilities}
                onChange={(e) => handleChange('abilities', e.target.value)}
                placeholder="描述角色的能力或技能..."
              />
            ) : (
              <div className="p-4 bg-gray-50 dark:bg-gray-900 rounded-lg border border-gray-200 dark:border-gray-700">
                <div className="prose prose-sm dark:prose-invert max-w-none">
                  {formData.abilities ? (
                    <ReactMarkdown remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeHighlight]}>
                      {formData.abilities}
                    </ReactMarkdown>
                  ) : (
                    <p className="text-gray-400 dark:text-gray-500">暂无描述</p>
                  )}
                </div>
              </div>
            )}
          </div>

          {/* 成长弧线 */}
          <div>
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              成长弧线
            </label>
            {isEditing ? (
              <textarea
                className="w-full h-32 px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg resize-none focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white"
                value={formData.growth_arc}
                onChange={(e) => handleChange('growth_arc', e.target.value)}
                placeholder="描述角色的成长轨迹和变化..."
              />
            ) : (
              <div className="p-4 bg-gray-50 dark:bg-gray-900 rounded-lg border border-gray-200 dark:border-gray-700">
                <div className="prose prose-sm dark:prose-invert max-w-none">
                  {formData.growth_arc ? (
                    <ReactMarkdown remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeHighlight]}>
                      {formData.growth_arc}
                    </ReactMarkdown>
                  ) : (
                    <p className="text-gray-400 dark:text-gray-500">暂无描述</p>
                  )}
                </div>
              </div>
            )}
          </div>

          {/* 人物关系 */}
          <div>
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              人物关系
            </label>
            {isEditing ? (
              <>
                <textarea
                  className="w-full h-32 px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg resize-none focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white font-mono text-sm"
                  value={typeof formData.relationships === 'string' ? formData.relationships : JSON.stringify(formData.relationships, null, 2)}
                  onChange={(e) => {
                    const value = e.target.value;
                    try {
                      // 尝试解析为JSON对象
                      const parsed = JSON.parse(value);
                      handleChange('relationships', parsed);
                    } catch {
                      // 解析失败,作为字符串处理
                      handleChange('relationships', value);
                    }
                  }}
                  placeholder={`[
  {
    "target": "关联对象姓名",
    "relation": "关系类型（如：宿敌、青梅竹马）",
    "attitude": "当前态度（如：嫉恨、暗慕）",
    "trend": "关系走向",
    "dynamic_description": "互动模式简述"
  }
]`}
                />
                {/* 可视化预览区域 */}
                {formData.relationships && typeof formData.relationships === 'object' && (
                  <div className="mt-3 p-4 bg-gray-50 dark:bg-gray-900 rounded-lg border border-gray-200 dark:border-gray-700">
                    <p className="text-xs font-medium text-gray-500 dark:text-gray-400 mb-2">关系预览:</p>
                    <div className="space-y-2">
                      {Array.isArray(formData.relationships) ? (
                        // 如果是数组格式(后端AI生成的标准格式)
                        formData.relationships.map((rel: any, idx: number) => (
                          <div key={idx} className="p-3 bg-white dark:bg-gray-800 rounded border border-gray-200 dark:border-gray-700">
                            <div className="flex items-start gap-2 mb-2">
                              <span className="inline-block px-2 py-1 text-xs font-medium bg-purple-100 text-purple-800 rounded dark:bg-purple-900 dark:text-purple-200 whitespace-nowrap">
                                {rel.target || '未知对象'}
                              </span>
                              <span className="text-sm font-medium text-gray-700 dark:text-gray-300">
                                {rel.relation || '未知关系'}
                              </span>
                            </div>
                            <div className="grid grid-cols-1 gap-1 text-xs text-gray-600 dark:text-gray-400">
                              <div><span className="font-medium">态度:</span> {rel.attitude || '未设置'}</div>
                              <div><span className="font-medium">走向:</span> {rel.trend || '未设置'}</div>
                              <div><span className="font-medium">互动:</span> {rel.dynamic_description || '未设置'}</div>
                            </div>
                          </div>
                        ))
                      ) : (
                        // 如果是对象格式(旧格式或自定义格式)
                        Object.entries(formData.relationships).map(([key, value]) => (
                          <div key={key} className="flex items-start gap-2">
                            <span className="inline-block px-2 py-1 text-xs font-medium bg-blue-100 text-blue-800 rounded dark:bg-blue-900 dark:text-blue-200 whitespace-nowrap">
                              {key}
                            </span>
                            <span className="text-sm text-gray-600 dark:text-gray-300">
                              {Array.isArray(value) ? value.join(', ') : String(value)}
                            </span>
                          </div>
                        ))
                      )}
                    </div>
                  </div>
                )}
              </>
            ) : (
              /* 查看模式 - 只显示关系预览 */
              formData.relationships ? (
                <div className="p-4 bg-gray-50 dark:bg-gray-900 rounded-lg border border-gray-200 dark:border-gray-700">
                  <div className="space-y-2">
                    {typeof formData.relationships === 'object' && Array.isArray(formData.relationships) ? (
                      formData.relationships.map((rel: any, idx: number) => (
                        <div key={idx} className="p-3 bg-white dark:bg-gray-800 rounded border border-gray-200 dark:border-gray-700">
                          <div className="flex items-start gap-2 mb-2">
                            <span className="inline-block px-2 py-1 text-xs font-medium bg-purple-100 text-purple-800 rounded dark:bg-purple-900 dark:text-purple-200 whitespace-nowrap">
                              {rel.target || '未知对象'}
                            </span>
                            <span className="text-sm font-medium text-gray-700 dark:text-gray-300">
                              {rel.relation || '未知关系'}
                            </span>
                          </div>
                          <div className="grid grid-cols-1 gap-1 text-xs text-gray-600 dark:text-gray-400">
                            <div><span className="font-medium">态度:</span> {rel.attitude || '未设置'}</div>
                            <div><span className="font-medium">走向:</span> {rel.trend || '未设置'}</div>
                            <div><span className="font-medium">互动:</span> {rel.dynamic_description || '未设置'}</div>
                          </div>
                        </div>
                      ))
                    ) : typeof formData.relationships === 'object' ? (
                      Object.entries(formData.relationships).map(([key, value]) => (
                        <div key={key} className="flex items-start gap-2">
                          <span className="inline-block px-2 py-1 text-xs font-medium bg-blue-100 text-blue-800 rounded dark:bg-blue-900 dark:text-blue-200 whitespace-nowrap">
                            {key}
                          </span>
                          <span className="text-sm text-gray-600 dark:text-gray-300">
                            {Array.isArray(value) ? value.join(', ') : String(value)}
                          </span>
                        </div>
                      ))
                    ) : (
                      <p className="text-gray-600 dark:text-gray-300">{formData.relationships}</p>
                    )}
                  </div>
                </div>
              ) : (
                <p className="text-gray-400 dark:text-gray-500">暂无关系数据</p>
              )
            )}
          </div>

          {/* 其他信息 */}
          <div>
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-2">
              其他信息
            </label>
            {isEditing ? (
              <textarea
                className="w-full h-32 px-4 py-2 border border-gray-300 dark:border-gray-600 rounded-lg resize-none focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-900 dark:text-white"
                value={formData.others || ''}
                onChange={(e) => handleChange('others', e.target.value)}
                placeholder="其他补充信息（AI生成时无法归类到其他字段的内容会放在这里）..."
              />
            ) : (
              <div className="p-4 bg-gray-50 dark:bg-gray-900 rounded-lg border border-gray-200 dark:border-gray-700">
                <div className="prose prose-sm dark:prose-invert max-w-none">
                  {formData.others ? (
                    <ReactMarkdown remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeHighlight]}>
                      {formData.others}
                    </ReactMarkdown>
                  ) : (
                    <p className="text-gray-400 dark:text-gray-500">暂无描述</p>
                  )}
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}