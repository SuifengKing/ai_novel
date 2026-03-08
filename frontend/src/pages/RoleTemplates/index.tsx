/* eslint-disable @typescript-eslint/no-unused-vars */
/* eslint-disable @typescript-eslint/no-explicit-any */
import { useState, useEffect, useCallback } from 'react';
import { 
  Plus, 
  Search, 
  Edit2, 
  Trash2,
  Sparkles,
  Filter,
  RefreshCw,
  X
} from 'lucide-react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import rehypeHighlight from 'rehype-highlight';
import 'highlight.js/styles/github-dark.css';
import { Header } from '@/components/layout/Header';
import { Sidebar } from '@/components/layout/Sidebar';
import Button from '@/components/common/Button';
import Card from '@/components/common/Card';
import Loading from '@/components/common/Loading';
import toast from '@/utils/toast';
import roleTemplateService from '@/services/roleTemplateService';
import type { 
  RoleTemplate, 
  CreateRoleTemplateParams, 
  MenuItem,
  GeneratorType 
} from '@/types';
import { ROUTES, GENERATOR_TYPES } from '@/constants/routes';

/**
 * 角色模板管理页面
 * 
 * 功能：
 * - 模板列表展示（卡片形式）
 * - 模板编辑（独立页面，左右分栏预览）
 * - 搜索、筛选、分页
 */
export default function RoleTemplates() {
  // ==================== 页面状态 ====================
  const [activeTab, setActiveTab] = useState<'list' | 'editor'>('list');
  
  // ==================== 列表状态 ====================
  const [templates, setTemplates] = useState<RoleTemplate[]>([]);
  const [loading, setLoading] = useState(false);
  const [total, setTotal] = useState(0);
  const [page, setPage] = useState(1);
  const [pageSize] = useState(10);
  
  // 筛选状态
  const [searchKeyword, setSearchKeyword] = useState('');
  const [filterGenerator, setFilterGenerator] = useState<GeneratorType>('');
  const [filterActive, setFilterActive] = useState<boolean | null>(null);
  const [showFilters, setShowFilters] = useState(false);
  
  // 编辑状态
  const [editingTemplate, setEditingTemplate] = useState<RoleTemplate | null>(null);

  // ==================== 菜单配置 ====================
  const globalMenuItems: MenuItem[] = [
    { id: 'home', label: '首页', icon: <span className="text-xl">🏠</span>, path: ROUTES.HOME },
    { id: 'inspiration', label: '灵感生成器', icon: <span className="text-xl">💡</span>, path: ROUTES.INSPIRATION },
    { id: 'ai-chat', label: 'AI对话', icon: <span className="text-xl">💬</span>, path: ROUTES.AI_CHAT },
    { id: 'role-templates', label: '角色模板', icon: <span className="text-xl">🎭</span>, path: ROUTES.ROLE_TEMPLATES },
    { id: 'settings', label: '设置', icon: <span className="text-xl">⚙️</span>, path: ROUTES.SETTINGS },
  ];

  // ==================== 数据加载 ====================
  const loadTemplates = useCallback(async () => {
    setLoading(true);
    try {
      const response = await roleTemplateService.getRoleTemplates({
        page,
        page_size: pageSize,
        name: searchKeyword || undefined,
        default_for: filterGenerator || undefined,
        is_active: filterActive !== null ? filterActive : undefined,
      });
      setTemplates(response.items);
      setTotal(response.total);
    } catch (error) {
      toast.error('加载角色模板失败');
    } finally {
      setLoading(false);
    }
  }, [page, pageSize, searchKeyword, filterGenerator, filterActive]);

  useEffect(() => {
    if (activeTab === 'list') {
      loadTemplates();
    }
  }, [activeTab, loadTemplates]);

  // ==================== 事件处理 ====================
  /**
   * 新建模板 - 切换到编辑页面
   */
  const handleCreate = () => {
    setEditingTemplate(null);
    setActiveTab('editor');
  };

  /**
   * 编辑模板 - 切换到编辑页面
   */
  const handleEdit = (template: RoleTemplate) => {
    setEditingTemplate(template);
    setActiveTab('editor');
  };

  /**
   * 删除模板
   */
  const handleDelete = async (template: RoleTemplate) => {
    // 检查是否为系统模板
    if (template.is_system) {
      toast.error('系统预设模板禁止删除');
      return;
    }
    
    if (!confirm('确定要删除这个角色模板吗？此操作不可恢复。')) {
      return;
    }
    
    try {
      await roleTemplateService.deleteRoleTemplate(template.id);
      toast.success('删除成功');
      loadTemplates();
    } catch (error: any) {
      const message = error?.response?.data?.detail || '删除失败';
      toast.error(message);
    }
  };

  /**
   * 编辑器保存成功后返回列表
   */
  const handleSaveSuccess = () => {
    setActiveTab('list');
    setEditingTemplate(null);
  };

  /**
   * 编辑器返回列表
   */
  const handleBack = () => {
    setActiveTab('list');
    setEditingTemplate(null);
  };

  /**
   * 重置筛选条件
   */
  const handleResetFilters = () => {
    setSearchKeyword('');
    setFilterGenerator('');
    setFilterActive(null);
    setPage(1);
  };

  // ==================== 辅助函数 ====================
  const getGeneratorLabel = (value: string) => {
    return GENERATOR_TYPES.find(t => t.value === value)?.label || '通用';
  };

  const totalPages = Math.ceil(total / pageSize);

  // ==================== 渲染 ====================
  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50/30 to-indigo-50/20">
      {/* 顶部导航栏 */}
      <Header />

      <div className="flex pt-16">
        {/* 左侧全局侧边栏 */}
        <Sidebar
          menuItems={globalMenuItems}
          activeMenu="role-templates"
          onMenuClick={(menuId) => {
            const menu = globalMenuItems.find(m => m.id === menuId);
            if (menu) {
              window.location.href = menu.path;
            }
          }}
        />

        {/* 主内容区域 */}
        <div className="flex-1 ml-64">
          {/* 列表页面 */}
          {activeTab === 'list' && (
            <div className="p-8">
              {/* 页面头部 */}
              <div className="mb-8">
                <div className="flex items-center justify-between">
                  <div>
                    <h1 className="text-3xl font-bold bg-gradient-to-r from-blue-600 to-indigo-600 bg-clip-text text-transparent">
                      角色模板管理
                    </h1>
                    <p className="mt-2 text-gray-600">
                      管理AI生成器的角色定义模板，统一配置系统提示词
                    </p>
                  </div>
                  <Button
                    variant="primary"
                    onClick={handleCreate}
                    icon={<Plus className="w-5 h-5" />}
                    className="bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 shadow-lg shadow-blue-500/25"
                  >
                    新建模板
                  </Button>
                </div>
              </div>

              {/* 筛选栏 */}
              <Card className="mb-6 p-4">
                <div className="flex items-center gap-4 flex-wrap">
                  {/* 搜索框 */}
                  <div className="relative flex-1 min-w-[200px]">
                    <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" />
                    <input
                      type="text"
                      placeholder="搜索模板名称..."
                      value={searchKeyword}
                      onChange={(e) => setSearchKeyword(e.target.value)}
                      className="w-full pl-10 pr-4 py-2 border border-gray-200 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all"
                    />
                  </div>

                  {/* 筛选器开关 */}
                  <Button
                    variant="ghost"
                    onClick={() => setShowFilters(!showFilters)}
                    icon={<Filter className="w-4 h-4" />}
                    className={showFilters ? 'text-blue-600 bg-blue-50' : ''}
                  >
                    筛选
                  </Button>

                  {/* 刷新按钮 */}
                  <Button
                    variant="ghost"
                    onClick={loadTemplates}
                    icon={<RefreshCw className={`w-4 h-4 ${loading ? 'animate-spin' : ''}`} />}
                  >
                    刷新
                  </Button>
                </div>

                {/* 高级筛选 */}
                {showFilters && (
                  <div className="mt-4 pt-4 border-t border-gray-100 flex items-center gap-4 flex-wrap">
                    {/* 生成器类型筛选 */}
                    <div className="flex items-center gap-2">
                      <label className="text-sm text-gray-600">生成器:</label>
                      <select
                        value={filterGenerator}
                        onChange={(e) => setFilterGenerator(e.target.value as GeneratorType)}
                        className="px-3 py-1.5 border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                      >
                        {GENERATOR_TYPES.map(type => (
                          <option key={type.value} value={type.value}>
                            {type.label}
                          </option>
                        ))}
                      </select>
                    </div>

                    {/* 状态筛选 */}
                    <div className="flex items-center gap-2">
                      <label className="text-sm text-gray-600">状态:</label>
                      <select
                        value={filterActive === null ? '' : String(filterActive)}
                        onChange={(e) => {
                          const value = e.target.value;
                          setFilterActive(value === '' ? null : value === 'true');
                        }}
                        className="px-3 py-1.5 border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
                      >
                        <option value="">全部</option>
                        <option value="true">启用</option>
                        <option value="false">禁用</option>
                      </select>
                    </div>

                    {/* 重置筛选 */}
                    <Button
                      variant="ghost"
                      size="sm"
                      onClick={handleResetFilters}
                      icon={<X className="w-4 h-4" />}
                    >
                      重置
                    </Button>
                  </div>
                )}
              </Card>

              {/* 模板列表 */}
              {loading ? (
                <div className="flex items-center justify-center py-20">
                  <Loading />
                </div>
              ) : templates.length === 0 ? (
                // 空状态
                <Card className="p-12 text-center">
                  <div className="text-6xl mb-4">🎭</div>
                  <h3 className="text-xl font-semibold text-gray-900 mb-2">
                    暂无角色模板
                  </h3>
                  <p className="text-gray-600 mb-6">
                    创建第一个角色模板，开始配置AI生成器的角色定义
                  </p>
                  <Button
                    variant="primary"
                    onClick={handleCreate}
                    icon={<Plus className="w-5 h-5" />}
                  >
                    新建模板
                  </Button>
                </Card>
              ) : (
                // 模板卡片网格
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                  {templates.map((template) => (
                    <Card 
                      key={template.id}
                      className="group cursor-pointer bg-white/80 backdrop-blur-sm border-0 shadow-lg hover:shadow-2xl hover:shadow-blue-500/25 transition-all duration-300 transform hover:-translate-y-1 hover:scale-[1.02]"
                      onClick={() => handleEdit(template)}
                    >
                      <div className="p-6">
                        {/* 头部 */}
                        <div className="flex justify-between items-start mb-4">
                          <div className="flex-1 min-w-0">
                            <div className="flex items-center gap-3 mb-3">
                              <div className={`p-2 rounded-lg shadow-md group-hover:shadow-lg transition-shadow flex-shrink-0 ${
                                template.is_system 
                                  ? 'bg-gradient-to-r from-amber-500 to-orange-500' 
                                  : 'bg-gradient-to-r from-blue-500 to-purple-500'
                              }`}>
                                <span className="text-2xl">🎭</span>
                              </div>
                              <h3 className="text-lg font-bold text-gray-900 truncate flex-1">
                                {template.name}
                              </h3>
                            </div>
                            <div className="flex items-center gap-2 flex-wrap">
                              {/* 系统模板标记 */}
                              {template.is_system && (
                                <span className="px-2 py-0.5 text-xs rounded-full bg-amber-100 text-amber-700 flex items-center gap-1">
                                  系统
                                </span>
                              )}
                              <span className={`px-2 py-0.5 text-xs rounded-full ${
                                template.is_active 
                                  ? 'bg-green-100 text-green-700' 
                                  : 'bg-gray-100 text-gray-600'
                              }`}>
                                {template.is_active ? '启用' : '禁用'}
                              </span>
                              {template.default_for && (
                                <span className="px-2 py-0.5 text-xs rounded-full bg-blue-100 text-blue-700">
                                  {getGeneratorLabel(template.default_for)}
                                </span>
                              )}
                            </div>
                          </div>
                          {/* 非系统模板显示删除按钮 */}
                          {!template.is_system && (
                            <Button
                              variant="danger"
                              size="sm"
                              onClick={(e) => {
                                e.stopPropagation();
                                handleDelete(template);
                              }}
                            >
                              删除
                            </Button>
                          )}
                        </div>

                        {/* 描述 */}
                        {template.description && (
                          <div className="p-3 bg-gradient-to-br from-blue-50 to-purple-50 rounded-lg mb-3">
                            <p className="text-sm text-gray-700 line-clamp-2">
                              {template.description}
                            </p>
                          </div>
                        )}

                        {/* 底部信息 */}
                        <div className="mt-4 pt-4 border-t border-gray-200/50 flex items-center justify-between">
                          <div className="flex items-center gap-1 text-xs text-gray-500">
                            <Sparkles className="w-3 h-3" />
                            <span>v{template.version}</span>
                          </div>
                          <p className="text-xs text-gray-500">
                            更新于 {new Date(template.updated_at).toLocaleDateString()}
                          </p>
                        </div>
                      </div>
                    </Card>
                  ))}
                </div>
              )}

              {/* 分页 */}
              {totalPages > 1 && (
                <div className="mt-6 flex items-center justify-between">
                  <div className="text-sm text-gray-600">
                    共 {total} 条记录，第 {page}/{totalPages} 页
                  </div>
                  <div className="flex items-center gap-2">
                    <Button
                      variant="ghost"
                      size="sm"
                      onClick={() => setPage(p => Math.max(1, p - 1))}
                      disabled={page === 1}
                    >
                      上一页
                    </Button>
                    {Array.from({ length: Math.min(5, totalPages) }, (_, i) => {
                      // 显示当前页附近的页码
                      let pageNum;
                      if (totalPages <= 5) {
                        pageNum = i + 1;
                      } else if (page <= 3) {
                        pageNum = i + 1;
                      } else if (page >= totalPages - 2) {
                        pageNum = totalPages - 4 + i;
                      } else {
                        pageNum = page - 2 + i;
                      }
                      return (
                        <button
                          key={pageNum}
                          onClick={() => setPage(pageNum)}
                          className={`w-8 h-8 rounded-lg text-sm font-medium transition-colors ${
                            page === pageNum
                              ? 'bg-blue-600 text-white'
                              : 'hover:bg-gray-100 text-gray-700'
                          }`}
                        >
                          {pageNum}
                        </button>
                      );
                    })}
                    <Button
                      variant="ghost"
                      size="sm"
                      onClick={() => setPage(p => Math.min(totalPages, p + 1))}
                      disabled={page === totalPages}
                    >
                      下一页
                    </Button>
                  </div>
                </div>
              )}
            </div>
          )}

          {/* 编辑页面 */}
          {activeTab === 'editor' && (
            <RoleTemplateEditor
              template={editingTemplate}
              onSaveSuccess={handleSaveSuccess}
              onBack={handleBack}
            />
          )}
        </div>
      </div>
    </div>
  );
}

/**
 * 角色模板编辑器组件
 * 
 * 功能：
 * - 全屏编辑体验
 * - 左右分栏：编辑 + Markdown实时预览
 * - 可拖拽调整分栏比例
 * - 字数统计
 */
interface RoleTemplateEditorProps {
  template: RoleTemplate | null;
  onSaveSuccess: () => void;
  onBack: () => void;
}

function RoleTemplateEditor({ template, onSaveSuccess, onBack }: RoleTemplateEditorProps) {
  // 是否为新建模式
  const isNew = !template;

  // 表单状态
  const [formData, setFormData] = useState<CreateRoleTemplateParams>({
    name: template?.name || '',
    description: template?.description || '',
    system_prompt: template?.system_prompt || '',
    is_active: template?.is_active ?? true,
  });

  // 编辑器状态
  const [splitRatio, setSplitRatio] = useState(50);
  const [isDragging, setIsDragging] = useState(false);
  const [saving, setSaving] = useState(false);
  const [isEditing, setIsEditing] = useState(isNew);

  // 是否为系统模板
  const isSystem = template?.is_system || false;

  // 编辑器容器ID
  const containerId = 'template-editor-container';

  /**
   * 获取生成器类型的显示标签
   */
  const getGeneratorLabel = (value: string) => {
    return GENERATOR_TYPES.find(t => t.value === value)?.label || '通用';
  };

  /**
   * 更新表单字段
   */
  const handleChange = (field: keyof CreateRoleTemplateParams, value: any) => {
    setFormData(prev => ({ ...prev, [field]: value }));
  };

  /**
   * 计算字数统计
   */
  const calculateStats = (text: string) => {
    const chars = text.length;
    const chinese = (text.match(/[\u4e00-\u9fa5\u3000-\u303f\uff00-\uffef]/g) || []).length;
    const english = (text.match(/[a-zA-Z]+/g) || []).length;
    const lines = text.split('\n').length;
    return { chars, chinese, english, lines };
  };

  const stats = calculateStats(formData.system_prompt);

  /**
   * 处理拖拽
   */
  const handleMouseDown = () => {
    setIsDragging(true);
  };

  useEffect(() => {
    const handleMouseMove = (e: MouseEvent) => {
      if (!isDragging) return;
      const container = document.getElementById(containerId);
      if (!container) return;
      const containerRect = container.getBoundingClientRect();
      const newLeftRatio = ((e.clientX - containerRect.left) / containerRect.width) * 100;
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

  /**
   * 保存模板
   */
  const handleSave = async () => {
    // 表单验证
    if (!formData.name.trim()) {
      toast.error('请输入模板名称');
      return;
    }
    if (!formData.system_prompt.trim()) {
      toast.error('请输入系统提示词');
      return;
    }

    setSaving(true);
    try {
      if (template) {
        await roleTemplateService.updateRoleTemplate(template.id, formData);
        toast.success('更新成功（已创建新版本）');
      } else {
        await roleTemplateService.createRoleTemplate(formData);
        toast.success('创建成功');
      }
      setIsEditing(false);
      onSaveSuccess();
    } catch (error) {
      toast.error(template ? '更新失败' : '创建失败');
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="h-full flex flex-col bg-white dark:bg-gray-800">
      {/* 头部操作栏 */}
      <div className="flex items-center justify-between px-6 py-4 border-b border-gray-200 dark:border-gray-700 bg-gradient-to-r from-blue-50 to-indigo-50 dark:from-gray-900 dark:to-gray-800 flex-shrink-0">
        <div className="flex items-center gap-4">
          <Button 
            variant="text" 
            onClick={onBack}
            className="text-gray-600 dark:text-gray-300 hover:text-gray-900 dark:hover:text-white"
          >
            ← 返回列表
          </Button>
          <div className="h-6 w-px bg-gray-300 dark:bg-gray-600" />
          <h2 className="text-xl font-bold text-gray-900 dark:text-white">
            {isNew ? '新建角色模板' : `编辑：${template?.name}`}
          </h2>
          {isSystem && (
            <span className="px-2 py-0.5 text-xs rounded-full bg-amber-100 text-amber-700">
              系统模板
            </span>
          )}
        </div>
        <div className="flex items-center gap-2">
          {!isEditing && !isNew && (
            <Button onClick={() => setIsEditing(true)} variant="secondary">
              <Edit2 className="w-4 h-4 mr-2" />
              编辑
            </Button>
          )}
          {isEditing && (
            <Button 
              onClick={handleSave} 
              disabled={saving}
              className="bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700"
            >
              {saving ? '保存中...' : (isNew ? '创建' : '保存（创建新版本）')}
            </Button>
          )}
        </div>
      </div>

      {/* 表单区域 */}
      <div className="px-6 py-4 border-b border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-900 flex-shrink-0">
        <div className="flex gap-4 flex-wrap">
          {/* 模板名称 */}
          <div className="flex-1 min-w-[200px]">
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
              模板名称 <span className="text-red-500">*</span>
            </label>
            <input
              type="text"
              className={`w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white ${
                !isEditing ? 'bg-gray-100 dark:bg-gray-700 cursor-not-allowed' : ''
              }`}
              value={formData.name}
              onChange={(e) => handleChange('name', e.target.value)}
              placeholder="如：网文主编、世界观架构师"
              disabled={!isEditing}
            />
          </div>

          {/* 描述 */}
          <div className="flex-1 min-w-[200px]">
            <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
              描述
            </label>
            <input
              type="text"
              className={`w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent dark:bg-gray-800 dark:text-white ${
                !isEditing ? 'bg-gray-100 dark:bg-gray-700 cursor-not-allowed' : ''
              }`}
              value={formData.description}
              onChange={(e) => handleChange('description', e.target.value)}
              placeholder="简要说明该角色的定位和适用场景"
              disabled={!isEditing}
            />
          </div>

          {/* 系统模板显示对应的生成器类型 */}
          {isSystem && template?.default_for && (
            <div className="w-48">
              <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-1">
                用于生成器
              </label>
              <input
                type="text"
                className="w-full px-3 py-2 border border-gray-300 dark:border-gray-600 rounded-lg bg-gray-100 dark:bg-gray-700 dark:text-white cursor-not-allowed"
                value={getGeneratorLabel(template.default_for)}
                disabled
              />
            </div>
          )}

          {/* 启用状态 */}
          <div className="flex items-end pb-1">
            <label className="flex items-center gap-2 cursor-pointer">
              <input
                type="checkbox"
                checked={formData.is_active}
                onChange={(e) => handleChange('is_active', e.target.checked)}
                disabled={!isEditing}
                className="w-4 h-4 text-blue-600 border-gray-300 rounded focus:ring-blue-500 disabled:cursor-not-allowed"
              />
              <span className="text-sm text-gray-700 dark:text-gray-300">启用</span>
            </label>
          </div>
        </div>
      </div>

      {/* 系统模板编辑提示 */}
      {isSystem && isEditing && !isNew && (
        <div className="px-6 py-3 bg-amber-50 dark:bg-amber-900/20 border-b border-amber-200 dark:border-amber-800">
          <p className="text-sm text-amber-700 dark:text-amber-300">
            💡 这是系统预设模板，保存后将创建新版本保留历史记录
          </p>
        </div>
      )}

      {/* 系统提示词编辑区域 */}
      <div className="flex-1 overflow-hidden p-6">
        {isEditing ? (
          // 编辑模式：左右分栏
          <div 
            id={containerId}
            className="flex border border-gray-300 dark:border-gray-600 rounded-lg overflow-hidden h-full min-h-[500px]"
          >
            {/* 左侧编辑器 */}
            <div
              className="flex flex-col bg-white dark:bg-gray-900 flex-shrink-0"
              style={{ width: `${splitRatio}%` }}
            >
              <div className="px-4 py-2 bg-gray-50 dark:bg-gray-800 border-b border-gray-200 dark:border-gray-700 flex justify-between items-center flex-shrink-0">
                <span className="text-sm font-medium text-gray-700 dark:text-gray-300">系统提示词</span>
                <span className="text-xs text-gray-500 dark:text-gray-400">
                  字符: {stats.chars} | 中文: {stats.chinese} | 英文: {stats.english} | 行数: {stats.lines}
                </span>
              </div>
              <textarea
                className="flex-1 w-full p-4 resize-none focus:outline-none font-mono text-sm leading-relaxed dark:bg-gray-900 dark:text-white"
                value={formData.system_prompt}
                onChange={(e) => handleChange('system_prompt', e.target.value)}
                placeholder="输入系统提示词，定义AI的角色和行为规则...&#10;&#10;建议包含以下部分：&#10;- Role: 角色定义&#10;- Context: 背景上下文&#10;- Task: 任务说明&#10;- Workflow: 工作流程&#10;- Constraints: 约束条件"
              />
            </div>

            {/* 可拖拽分隔条 */}
            <div
              className={`w-1 cursor-col-resize flex items-center justify-center flex-shrink-0 transition-colors ${
                isDragging 
                  ? 'bg-blue-500' 
                  : 'bg-gray-200 dark:bg-gray-700 hover:bg-blue-400 dark:hover:bg-blue-600'
              }`}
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
                <span className="text-sm font-medium text-gray-700 dark:text-gray-300">Markdown 预览</span>
              </div>
              <div className="flex-1 p-4 overflow-auto prose prose-sm dark:prose-invert max-w-none">
                {formData.system_prompt ? (
                  <ReactMarkdown
                    remarkPlugins={[remarkGfm]}
                    rehypePlugins={[rehypeHighlight]}
                  >
                    {formData.system_prompt}
                  </ReactMarkdown>
                ) : (
                  <div className="text-gray-400 dark:text-gray-500 text-sm text-center py-16">
                    输入内容后将在此处显示预览...
                  </div>
                )}
              </div>
            </div>
          </div>
        ) : (
          // 查看模式：只显示预览
          <div className="h-full overflow-auto bg-white dark:bg-gray-800 rounded-lg border border-gray-200 dark:border-gray-700">
            <div className="px-6 py-4 border-b border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-900 flex-shrink-0">
              <span className="text-sm font-medium text-gray-700 dark:text-gray-300">系统提示词</span>
            </div>
            <div className="p-6 prose prose-lg dark:prose-invert max-w-none">
              {formData.system_prompt ? (
                <ReactMarkdown
                  remarkPlugins={[remarkGfm]}
                  rehypePlugins={[rehypeHighlight]}
                >
                  {formData.system_prompt}
                </ReactMarkdown>
              ) : (
                <div className="text-gray-400 dark:text-gray-500 text-center py-16">
                  暂无内容，点击右上角"编辑"按钮添加
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}