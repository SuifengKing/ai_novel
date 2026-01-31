# AI小说创作工具前端 - 技术方案实现文档

## 文档更新记录

### 2026-01-31 - UI现代化设计优化
- **Header组件优化**：添加渐变背景（`bg-gradient-to-r from-blue-600 via-purple-600 to-pink-600`）和玻璃拟态效果（`backdrop-blur-md`）
- **Sidebar组件优化**：菜单项添加现代化样式，悬停时有渐变边框和动画效果，激活状态更加突出
- **首页优化**：添加渐变背景，项目卡片使用玻璃拟态效果，悬停时有阴影和缩放动画
- **基础信息页优化**：统计卡片使用渐变背景和玻璃拟态，表单输入框添加现代化样式
- **世界观/角色/场景页优化**：列表卡片统一使用现代化设计，包括渐变背景、玻璃拟态、悬停动画和阴影效果
- **统一设计语言**：
  - 主色调：蓝紫渐变（`from-blue-500 to-purple-500`）
  - 卡片样式：`bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm border-0 shadow-lg`
  - 悬停效果：`hover:shadow-2xl hover:shadow-blue-500/25 transform hover:-translate-y-1 hover:scale-[1.02]`
  - 空状态：使用渐变圆形背景和脉冲动画

### 2026-01-31 - AI生成器功能重构
- 创建独立的AI生成页面（世界观、角色、场景、大纲、细纲、章节）
- 添加AI生成器配置面板组件（AIGenerateConfigPanel）
- 支持选择AI配置、模型和输入自定义提示词（custom_prompt）
- 生成结果回显到编辑器，用户可修改后保存
- 各页面添加AI生成入口按钮，跳转到专用生成页面
- 更新AI服务层，添加custom_prompt参数支持
- 灵感生成器参数统一为custom_prompt
- 将灵感生成器从项目菜单移到全局菜单，路径改为 `/inspiration`
- 更新所有生成页面为编辑器式布局（Character、Scene、Outline、DetailedOutline、Chapter）

### 2026-01-29 - 编辑器优化和Markdown支持
- 角色关系字段优化 - 支持智能JSON解析
- 世界观新增others字段 - 支持Markdown显示
- 场景、大纲、细纲添加Markdown编辑器
- 章节编辑器重构 - 从TipTap改为纯文本编辑器
- 实现查看和编辑模式切换
- 优化页面布局和空间利用率
- 修复左侧菜单高亮问题
- 添加实时字数统计功能
- 修复章节选择器功能

---

## 1. 文档概述

### 1.1 文档目的
本文档详细描述AI小说创作工具前端的技术实现方案，包括项目架构、技术栈、核心功能实现、数据流设计、API集成、性能优化等内容，为开发实施提供详细的技术指导。

### 1.2 技术栈
- **前端框架**: React 18+ / Next.js 14+
- **状态管理**: Zustand
- **路由**: React Router / Next.js App Router
- **UI组件库**: shadcn/ui（基于Radix UI）
- **样式方案**: Tailwind CSS
- **图标库**: Lucide Icons
- **富文本编辑器**: Tiptap（基于ProseMirror）
- **Markdown支持**: react-markdown、remark-gfm、rehype-highlight
- **数据可视化**: Recharts、D3.js
- **HTTP客户端**: Axios
- **表单处理**: React Hook Form
- **日期处理**: Day.js
- **国际化**: i18next
- **测试**: Vitest + Testing Library
- **构建工具**: Vite
- **代码规范**: ESLint + Prettier
- **Git Hooks**: Husky + lint-staged

### 1.3 开发原则
- 所有代码使用中文注释
- 遵循React最佳实践和Hooks规范
- 组件化开发，高内聚低耦合
- 响应式设计，适配多端
- 性能优先，优化用户体验
- 遵循WCAG 2.1 AA级可访问性标准

---

## 2. 项目架构

### 2.1 整体架构

```
┌─────────────────────────────────────────────────────────┐
│                     前端应用层                            │
├─────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐      │
│  │  页面组件    │  │  业务组件    │  │  通用组件    │      │
│  │  (Pages)    │  │  (Features) │  │  (Shared)   │      │
│  └─────────────┘  └─────────────┘  └─────────────┘      │
├─────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐      │
│  │  状态管理    │  │  路由管理    │  │  API服务层   │      │
│  │  (Zustand)  │  │ (Router)    │  │  (Services) │      │
│  └─────────────┘  └─────────────┘  └─────────────┘      │
├─────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐      │
│  │  工具库      │  │  类型定义    │  │  常量配置    │      │
│  │  (Utils)    │  │  (Types)    │  │  (Config)   │      │
│  └─────────────┘  └─────────────┘  └─────────────┘      │
├─────────────────────────────────────────────────────────┤
│                    后端API服务                            │
│              (FastAPI + PostgreSQL)                      │
└─────────────────────────────────────────────────────────┘
```

### 2.2 目录结构

```
frontend/
├── public/                 # 静态资源
│   ├── favicon.ico
│   └── logo.png
├── src/
│   ├── assets/            # 资源文件
│   │   ├── images/
│   │   └── styles/
│   ├── components/        # 组件
│   │   ├── common/       # 通用组件
│   │   │   ├── Button/
│   │   │   ├── Input/
│   │   │   ├── Card/
│   │   │   ├── Modal/
│   │   │   ├── Toast/
│   │   │   ├── Loading/
│   │   │   └── ...
│   │   ├── layout/       # 布局组件
│   │   │   ├── Header/
│   │   │   ├── Sidebar/
│   │   │   ├── Footer/
│   │   │   └── ...
│   │   └── features/     # 业务组件
│   │       ├── project/
│   │       │   ├── ProjectList/
│   │       │   ├── ProjectCard/
│   │       │   └── ...
│   │       ├── worldview/
│   │       ├── character/
│   │       ├── scene/
│   │       ├── outline/
│   │       ├── detailed-outline/
│   │       ├── chapter/
│   │       ├── ai/
│   │       │   ├── AIChat/
│   │       │   ├── InspirationGenerator/
│   │       │   └── ...
│   │       └── version/
│   ├── pages/             # 页面
│   │   ├── Home/         # 首页（项目列表）
│   │   │   ├── index.tsx
│   │   │   └── components/
│   │   ├── Project/      # 项目详情页
│   │   │   ├── index.tsx
│   │   │   ├── BasicInfo/
│   │   │   ├── Worldview/
│   │   │   ├── Character/
│   │   │   ├── Scene/
│   │   │   ├── Outline/
│   │   │   ├── DetailedOutline/
│   │   │   ├── Chapter/
│   │   │   ├── TextOptimization/
│   │   │   └── Settings/
│   │   ├── AIChat/       # AI对话页
│   │   ├── Inspiration/  # 灵感生成器
│   │   ├── Version/      # 历史版本页
│   │   └── Settings/     # 设置页
│   ├── stores/           # 状态管理（Zustand）
│   │   ├── projectStore.ts
│   │   ├── worldviewStore.ts
│   │   ├── characterStore.ts
│   │   ├── sceneStore.ts
│   │   ├── outlineStore.ts
│   │   ├── detailedOutlineStore.ts
│   │   ├── chapterStore.ts
│   │   ├── aiStore.ts
│   │   ├── uiStore.ts
│   │   └── index.ts
│   ├── services/         # API服务层
│   │   ├── api.ts        # Axios实例配置
│   │   ├── projectService.ts
│   │   ├── worldviewService.ts
│   │   ├── characterService.ts
│   │   ├── sceneService.ts
│   │   ├── outlineService.ts
│   │   ├── detailedOutlineService.ts
│   │   ├── chapterService.ts
│   │   ├── aiService.ts
│   │   └── index.ts
│   ├── hooks/            # 自定义Hooks
│   │   ├── useProject.ts
│   │   ├── useAI.ts
│   │   ├── useDebounce.ts
│   │   ├── useLocalStorage.ts
│   │   ├── useTheme.ts
│   │   └── ...
│   ├── utils/            # 工具函数
│   │   ├── date.ts
│   │   ├── format.ts
│   │   ├── validation.ts
│   │   ├── diff.ts       # 版本对比
│   │   └── export.ts     # 数据导出
│   ├── types/            # TypeScript类型定义
│   │   ├── project.ts
│   │   ├── worldview.ts
│   │   ├── character.ts
│   │   ├── scene.ts
│   │   ├── outline.ts
│   │   ├── chapter.ts
│   │   ├── ai.ts
│   │   └── index.ts
│   ├── constants/        # 常量配置
│   │   ├── api.ts        # API端点
│   │   ├── routes.ts     # 路由配置
│   │   ├── theme.ts      # 主题配置
│   │   └── ...
│   ├── styles/           # 全局样式
│   │   ├── globals.css
│   │   └── tailwind.css
│   ├── locales/          # 国际化语言包
│   │   ├── zh-CN.json
│   │   ├── zh-TW.json
│   │   └── en.json
│   ├── App.tsx           # 根组件
│   ├── main.tsx          # 入口文件
│   └── vite-env.d.ts
├── tests/                # 测试文件
│   ├── unit/
│   ├── integration/
│   └── e2e/
├── .env.example          # 环境变量示例
├── .eslintrc.js          # ESLint配置
├── .prettierrc           # Prettier配置
├── tailwind.config.js    # Tailwind CSS配置
├── tsconfig.json         # TypeScript配置
├── vite.config.ts        # Vite配置
└── package.json          # 项目依赖
```

### 2.3 技术选型说明

#### 2.3.1 React 18+ / Next.js 14+
- **选择原因**：
  - React生态成熟，社区活跃
  - 组件化开发，易于维护
  - Hooks提供强大的状态管理能力
  - Next.js提供SSR/SSG能力，提升性能
  - 优秀的开发体验和工具链

#### 2.3.2 Zustand
- **选择原因**：
  - 轻量级（< 1KB）
  - API简洁，学习成本低
  - 支持TypeScript
  - 无需Provider包裹
  - 支持中间件（持久化、开发工具等）

#### 2.3.3 shadcn/ui
- **选择原因**：
  - 基于Radix UI，可访问性好
  - 完全可定制，不依赖特定设计系统
  - 组件代码复制到项目中，完全可控
  - 使用Tailwind CSS，样式统一
  - 现代化设计，符合PRD要求

#### 2.3.4 Tiptap
- **选择原因**：
  - 基于ProseMirror，功能强大
  - 支持Markdown语法
  - 高度可扩展，可自定义节点和标记
  - 支持协作编辑（未来可扩展）
  - 优秀的TypeScript支持

#### 2.3.5 Recharts + D3.js
- **选择原因**：
  - Recharts：React生态，易于使用，适合简单图表
  - D3.js：功能强大，适合复杂可视化（如人物关系网络）
  - 两者结合，满足不同需求

---

## 3. 核心功能实现方案

### 3.1 项目管理功能

#### 3.1.1 项目列表页（首页）

**组件结构**:
```
Home/
├── index.tsx              # 主组件
├── ProjectList.tsx        # 项目列表
├── ProjectCard.tsx        # 项目卡片
├── ProjectFilter.tsx      # 筛选器
├── CreateProjectModal.tsx # 创建项目模态框
└── ProjectStats.tsx       # 项目统计
```

**实现要点**:
1. 使用`useProject` Hook获取项目列表
2. 实现搜索、筛选、排序功能
3. 响应式布局：移动端单列，桌面端多列
4. 项目卡片支持拖拽排序（使用react-beautiful-dnd）
5. 实现批量操作（删除、归档）
6. 骨架屏加载状态

**状态管理**:
```typescript
// stores/projectStore.ts
interface ProjectStore {
  projects: Project[];
  loading: boolean;
  error: string | null;
  fetchProjects: (params?: QueryParams) => Promise<void>;
  createProject: (data: CreateProjectData) => Promise<Project>;
  updateProject: (id: number, data: UpdateProjectData) => Promise<void>;
  deleteProject: (id: number) => Promise<void>;
}
```

**API集成**:
```typescript
// services/projectService.ts
export const projectService = {
  // 获取项目列表
  getProjects: (params?: QueryParams) => 
    api.get<PaginatedResponse<Project>>('/api/v1/projects', { params }),
  
  // 创建项目
  createProject: (data: CreateProjectData) => 
    api.post<Project>('/api/v1/projects', data),
  
  // 更新项目
  updateProject: (id: number, data: UpdateProjectData) => 
    api.put<Project>(`/api/v1/projects/${id}`, data),
  
  // 删除项目
  deleteProject: (id: number) => 
    api.delete(`/api/v1/projects/${id}`),
};
```

#### 3.1.2 项目详情页

**组件结构**:
```
Project/
├── index.tsx              # 主组件（布局）
├── Header.tsx             # 顶部信息栏
├── Sidebar.tsx            # 左侧导航菜单
├── AIPanel.tsx            # 右侧AI辅助面板
├── BasicInfo/             # 基础信息
├── Worldview/             # 世界观
├── Character/             # 角色
├── Scene/                 # 场景
├── Outline/               # 大纲
├── DetailedOutline/       # 细纲
├── Chapter/               # 章节
├── TextOptimization/      # 文本优化
└── Settings/              # 项目设置
```

**实现要点**:
1. 三栏布局：左侧导航 + 中间内容 + 右侧AI面板
2. 左侧菜单按创作流程排序
3. 右侧AI面板根据当前页面上下文显示相关功能
4. 实时保存（使用防抖，30秒自动保存）
5. 面包屑导航

**路由配置**:
```typescript
// constants/routes.ts
export const projectRoutes = [
  {
    path: '/project/:projectId',
    component: ProjectLayout,
    children: [
      { path: 'basic-info', component: BasicInfo },
      { path: 'worldview', component: Worldview },
      { path: 'character', component: Character },
      { path: 'scene', component: Scene },
      { path: 'outline', component: Outline },
      { path: 'detailed-outline', component: DetailedOutline },
      { path: 'chapter', component: Chapter },
      { path: 'text-optimization', component: TextOptimization },
      { path: 'settings', component: ProjectSettings },
    ],
  },
];
```

### 3.2 世界观管理功能

**组件结构**:
```
Worldview/
├── index.tsx              # 主组件
├── WorldviewList.tsx      # 世界观列表
├── WorldviewEditor.tsx    # 世界观编辑器
├── TabView.tsx            # 标签页视图
│   ├── EraBackground.tsx   # 时代背景
│   ├── Geography.tsx       # 地理环境
│   ├── SocialStructure.tsx # 社会结构
│   ├── CultureCustoms.tsx  # 文化风俗
│   ├── InternalRules.tsx   # 内部逻辑规则
│   └── Others.tsx          # 其他信息（新增）
└── AIGenerateButton.tsx   # AI生成按钮
```

**实现要点**:
1. 使用标签页（Tabs）展示不同维度
2. Markdown编辑器（左右分栏）编辑内容
3. 新增"其他信息"标签页
4. 版本切换功能
5. AI生成世界观（调用后端API）
6. 实时保存
7. 查看和编辑模式切换

**版本管理**:
```typescript
// hooks/useVersion.ts
export const useVersion = (resourceType: string) => {
  const [versions, setVersions] = useState<Version[]>([]);
  const [currentVersion, setCurrentVersion] = useState<Version | null>(null);
  
  const fetchVersions = async (projectId: number) => {
    const response = await api.get(`/api/v1/projects/${projectId}/${resourceType}`);
    setVersions(response.data.items);
    setCurrentVersion(response.data.items.find(v => v.is_active));
  };
  
  const switchVersion = async (versionId: number) => {
    // 切换版本逻辑
  };
  
  return { versions, currentVersion, fetchVersions, switchVersion };
};
```

### 3.3 角色管理功能

**组件结构**:
```
Character/
├── index.tsx              # 主组件
├── CharacterList.tsx      # 角色列表
├── CharacterCard.tsx      # 角色卡片
├── CharacterEditor.tsx    # 角色编辑器
├── RelationshipGraph.tsx  # 人物关系网络（D3.js）
├── SearchFilter.tsx       # 搜索筛选
└── AIGenerateButton.tsx   # AI生成按钮
```

**实现要点**:
1. 角色卡片列表展示
2. 角色关系字段优化：使用Any类型，支持灵活格式
3. 智能JSON解析：尝试解析，失败则作为纯文本
4. 关系预览：支持数组格式（后端标准）和对象格式
5. 人物关系网络可视化（D3.js力导向图）
6. 角色搜索和筛选
7. AI生成角色档案
8. 角色导出（Markdown、JSON）

**人物关系网络实现**:
```typescript
// components/features/character/RelationshipGraph.tsx
import * as d3 from 'd3';

interface RelationshipGraphProps {
  characters: Character[];
  onNodeClick: (character: Character) => void;
}

export const RelationshipGraph: React.FC<RelationshipGraphProps> = ({
  characters,
  onNodeClick,
}) => {
  const svgRef = useRef<SVGSVGElement>(null);
  
  useEffect(() => {
    if (!svgRef.current) return;
    
    const svg = d3.select(svgRef.current);
    const width = svgRef.current.clientWidth;
    const height = svgRef.current.clientHeight;
    
    // 创建力导向图
    const simulation = d3.forceSimulation(nodes)
      .force('link', d3.forceLink(links).distance(100))
      .force('charge', d3.forceManyBody().strength(-300))
      .force('center', d3.forceCenter(width / 2, height / 2));
    
    // 渲染节点和连线
    // ...
    
    return () => simulation.stop();
  }, [characters]);
  
  return <svg ref={svgRef} width="100%" height="400px" />;
};
```

### 3.4 场景管理功能

**组件结构**:
```
Scene/
├── index.tsx              # 主组件
├── SceneList.tsx          # 场景列表
├── SceneCard.tsx          # 场景卡片
├── SceneEditor.tsx        # 场景编辑器
├── SceneTypeSelect.tsx    # 场景类型选择
├── ImageUpload.tsx        # 图片上传
└── AIGenerateButton.tsx   # AI生成按钮
```

**实现要点**:
1. 场景卡片列表展示
2. 场景描述使用Markdown编辑器（左右分栏）
3. 查看和编辑模式切换
4. 实时字数统计
5. 可拖拽的分隔条
6. 场景分类管理
7. 场景图片上传（使用react-dropzone）
8. AI生成场景描述
9. 场景预览（缩略图悬停放大）

### 3.5 大纲管理功能

**组件结构**:
```
Outline/
├── index.tsx              # 主组件
├── OutlineList.tsx        # 大纲列表
├── OutlineEditor.tsx      # 大纲编辑器
└── AIGenerateButton.tsx   # AI生成按钮
```

**实现要点**:
1. 大纲内容使用Markdown编辑器（左右分栏）
2. 查看和编辑模式切换
3. 实时字数统计
4. 可拖拽的分隔条
5. 占满整个宽度（max-w-none）
6. AI生成大纲

**树状视图实现**:
```typescript
// components/features/outline/TreeView.tsx
interface TreeNodeProps {
  node: OutlineNode;
  level: number;
  onMove: (dragId: string, dropId: string) => void;
  onDelete: (id: string) => void;
  onEdit: (id: string, data: any) => void;
}

export const TreeView: React.FC<{ nodes: OutlineNode[] }> = ({ nodes }) => {
  return (
    <div className="outline-tree">
      {nodes.map(node => (
        <TreeNode key={node.id} node={node} level={0} />
      ))}
    </div>
  );
};
```

### 3.6 细纲管理功能

**组件结构**:
```
DetailedOutline/
├── index.tsx              # 主组件
├── DetailedOutlineEditor.tsx # 细纲编辑器
└── AIGenerateButton.tsx   # AI生成按钮
```

**实现要点**:
1. 细纲内容使用Markdown编辑器（左右分栏）
2. 查看和编辑模式切换
3. 实时字数统计
4. 可拖拽的分隔条
5. 表单字段紧凑布局（关联大纲、章节编号并排）
6. 卡片分组布局
7. AI生成细纲
8. 细纲导出

### 3.7 章节管理功能

**组件结构**:
```
Chapter/
├── index.tsx              # 主组件
├── ChapterSelector.tsx    # 章节选择器
├── ChapterEditor.tsx      # 章节编辑器（纯文本）
├── ChapterEditorWrapper.tsx # 编辑器包装组件
├── WordCount.tsx          # 字数统计
├── AIGenerateButton.tsx   # AI生成按钮
└── AIPolishButton.tsx     # AI润色按钮
```

**实现要点**:
1. 纯文本编辑器（原生textarea），专注写作体验
2. 优雅的衬线字体和纸张背景
3. 实时字数统计（总字数、中文、英文、段落、行数）
4. 暗色/明亮模式切换
5. 全屏模式
6. AI生成章节（流式输出）
7. AI润色（对比视图）
8. 自动保存（30秒或离开页面时）
9. 快捷键支持（Ctrl+S保存、Esc退出全屏）

**设计特点**:
- 衬线字体：Georgia、宋体等，像纸质书
- 行高1.8，阅读舒适
- 暖色背景(#faf9f7)，护眼舒适
- 首行缩进2字符，符合中文排版习惯
- 居中布局，最大宽度1000px

**字数统计**:
```typescript
const calculateStats = (text: string) => {
  const chars = text.length;
  const chinese = (text.match(/[\u4e00-\u9fa5]/g) || []).length;
  const english = (text.match(/[a-zA-Z]+/g) || []).length;
  const paragraphs = text.split('\n\n').length;
  const lines = text.split('\n').length;
  return { chars, chinese, english, paragraphs, lines };
};
```

### 3.8 AI功能

#### 3.8.1 AI对话

**组件结构**:
```
AIChat/
├── index.tsx              # 主组件
├── ChatInterface.tsx      # 对话界面
├── MessageList.tsx        # 消息列表
├── MessageBubble.tsx      # 消息气泡
├── InputBox.tsx           # 输入框
├── TemplateSelector.tsx   # 模板选择器
├── SessionList.tsx        # 会话列表
└── TypingIndicator.tsx    # 打字动画
```

**实现要点**:
1. 消息气泡设计（用户右侧，AI左侧）
2. 流式输出（使用EventSource或SSE）
3. 打字动画
4. Markdown渲染（使用react-markdown）
5. 对话模板选择（作家、编辑、审稿人等）
6. 对话历史持久化
7. 消息复制、删除
8. 对话导出

**流式输出实现**:
```typescript
// hooks/useAIChat.ts
export const useAIChat = () => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isStreaming, setIsStreaming] = useState(false);
  
  const sendMessage = async (content: string, sessionId: string) => {
    setIsStreaming(true);
    
    // 添加用户消息
    setMessages(prev => [...prev, { role: 'user', content }]);
    
    try {
      // 使用EventSource接收流式响应
      const eventSource = new EventSource(
        `/api/v1/ai/chat/stream?session_id=${sessionId}`
      );
      
      eventSource.onmessage = (event) => {
        const data = JSON.parse(event.data);
        
        if (data.type === 'chunk') {
          // 追加AI回复
          setMessages(prev => {
            const lastMessage = prev[prev.length - 1];
            if (lastMessage.role === 'assistant') {
              return [
                ...prev.slice(0, -1),
                { ...lastMessage, content: lastMessage.content + data.content },
              ];
            }
            return [...prev, { role: 'assistant', content: data.content }];
          });
        } else if (data.type === 'done') {
          setIsStreaming(false);
          eventSource.close();
        }
      };
      
      // 发送消息
      await api.post(`/api/v1/ai/chat/${sessionId}/messages`, { content });
    } catch (error) {
      setIsStreaming(false);
      console.error('发送消息失败:', error);
    }
  };
  
  return { messages, isStreaming, sendMessage };
};
```

#### 3.8.2 灵感生成器

**组件结构**:
```
InspirationGenerator/
├── index.tsx              # 主组件
├── InputArea.tsx          # 输入区域
├── KeywordTags.tsx        # 关键词标签
├── ResultCards.tsx        # 结果卡片
├── ResultCard.tsx         # 单个结果卡片
└── GenerateButton.tsx     # 生成按钮
```

**实现要点**:
1. 多关键词输入（标签式）
2. 生成数量选择
3. 生成风格选择
4. 结果卡片展示
5. 结果收藏
6. 结果导出
7. 一键应用（将结果应用到当前项目）

#### 3.8.3 AI生成器（世界观/角色/大纲/细纲/章节）

**组件结构**:
```
AIGenerator/
├── index.tsx              # 主组件
├── ConfigPanel.tsx        # 配置面板
�├── ReferenceSelector.tsx  # 参考内容选择
├── PreviewPanel.tsx       # 预览面板
├── EditPanel.tsx          # 编辑面板
├── GenerateButton.tsx     # 生成按钮
├── ApplyButton.tsx        # 应用按钮
└── ProgressBar.tsx        # 进度条
```

**实现要点**:
1. 配置区域（生成参数设置）
2. 参考内容选择
3. 生成结果预览
4. 生成结果编辑
5. 流式输出
6. 暂停/继续
7. 重新生成
8. 部分应用/全部应用

#### 3.8.4 AI润色

**组件结构**:
```
AIPolish/
├── index.tsx              # 主组件
├── PolishSelector.tsx     # 润色选择器（选中/全文）
├── StyleSelector.tsx      # 风格选择器
├── ComparisonView.tsx     # 对比视图
├── DiffViewer.tsx         # 差异查看器
└── ApplyButton.tsx        # 应用按钮
```

**实现要点**:
1. 选中内容润色
2. 全文润色
3. 润色风格选择（正式、口语、文艺等）
4. 对比视图（原文 vs 润色后）
5. 差异高亮显示（使用react-diff-viewer）
6. 一键应用
7. 撤销/重做

**差异对比实现**:
```typescript
// components/features/ai/AIPolish/ComparisonView.tsx
import ReactDiffViewer from 'react-diff-viewer';

interface ComparisonViewProps {
  original: string;
  modified: string;
  onApply: (content: string) => void;
}

export const ComparisonView: React.FC<ComparisonViewProps> = ({
  original,
  modified,
  onApply,
}) => {
  return (
    <div className="comparison-view">
      <ReactDiffViewer
        oldValue={original}
        newValue={modified}
        splitView={true}
        useDarkTheme={false}
      />
      <Button onClick={() => onApply(modified)}>应用润色</Button>
    </div>
  );
};
```

### 3.9 历史版本功能

**组件结构**:
```
Version/
├── index.tsx              # 主组件
├── VersionList.tsx        # 版本列表（时间线）
├── VersionItem.tsx        # 版本项
├── ContentViewer.tsx      # 内容展示区
├── DiffViewer.tsx         # 差异查看器
├── RestoreButton.tsx      # 恢复按钮
└── SearchFilter.tsx       # 搜索筛选
```

**实现要点**:
1. 时间线设计展示版本列表
2. 版本搜索和筛选
3. 版本对比（并排视图或统一视图）
4. 差异高亮
5. 一键恢复

### 3.10 设置功能

**组件结构**:
```
Settings/
├── index.tsx              # 主组件
├── Tabs.tsx               # 标签页
├── AIConfig/              # AI配置
│   ├── APIConfigList.tsx
│   ├── APIConfigForm.tsx
│   └── ModelSelector.tsx
├── Preferences/           # 个人偏好
│   ├── LanguageSelector.tsx
│   ├── FontSelector.tsx
│   ├── EditorSettings.tsx
│   └── AutoSaveSettings.tsx
├── Shortcuts/             # 快捷键
│   ├── ShortcutList.tsx
│   └── ShortcutEditor.tsx
├── Theme/                 # 主题设置
│   ├── ThemeSelector.tsx
│   └── ThemePreview.tsx
└── DataManagement/        # 数据管理
    ├── ExportButton.tsx
    ├── BackupButton.tsx
    └── CleanupButton.tsx
```

**实现要点**:
1. 标签页设计
2. AI服务商配置
3. API配置（URL、Key）
4. 模型选择
5. 参数设置（温度、最大token数等）
6. 主题切换（亮色/暗色）
7. 数据导出、备份、清理

---

## 4. 数据流和状态管理

### 4.1 状态管理架构

使用Zustand进行全局状态管理，按功能模块拆分Store。

#### 4.1.1 项目Store

```typescript
// stores/projectStore.ts
import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';

interface ProjectState {
  // 状态
  projects: Project[];
  currentProject: Project | null;
  loading: boolean;
  error: string | null;
  
  // 操作
  fetchProjects: (params?: QueryParams) => Promise<void>;
  fetchProject: (id: number) => Promise<void>;
  createProject: (data: CreateProjectData) => Promise<Project>;
  updateProject: (id: number, data: UpdateProjectData) => Promise<void>;
  deleteProject: (id: number) => Promise<void>;
  setCurrentProject: (project: Project | null) => void;
  clearError: () => void;
}

export const useProjectStore = create<ProjectState>()(
  devtools(
    persist(
      (set, get) => ({
        // 初始状态
        projects: [],
        currentProject: null,
        loading: false,
        error: null,
        
        // 获取项目列表
        fetchProjects: async (params) => {
          set({ loading: true, error: null });
          try {
            const response = await projectService.getProjects(params);
            set({ projects: response.data.items, loading: false });
          } catch (error: any) {
            set({ error: error.message, loading: false });
          }
        },
        
        // 获取项目详情
        fetchProject: async (id) => {
          set({ loading: true, error: null });
          try {
            const response = await projectService.getProject(id);
            set({ currentProject: response.data, loading: false });
          } catch (error: any) {
            set({ error: error.message, loading: false });
          }
        },
        
        // 创建项目
        createProject: async (data) => {
          set({ loading: true, error: null });
          try {
            const response = await projectService.createProject(data);
            set({ 
              projects: [...get().projects, response.data],
              loading: false 
            });
            return response.data;
          } catch (error: any) {
            set({ error: error.message, loading: false });
            throw error;
          }
        },
        
        // 更新项目
        updateProject: async (id, data) => {
          set({ loading: true, error: null });
          try {
            const response = await projectService.updateProject(id, data);
            set({
              projects: get().projects.map(p => 
                p.id === id ? response.data : p
              ),
              currentProject: get().currentProject?.id === id 
                ? response.data 
                : get().currentProject,
              loading: false,
            });
          } catch (error: any) {
            set({ error: error.message, loading: false });
            throw error;
          }
        },
        
        // 删除项目
        deleteProject: async (id) => {
          set({ loading: true, error: null });
          try {
            await projectService.deleteProject(id);
            set({
              projects: get().projects.filter(p => p.id !== id),
              loading: false,
            });
          } catch (error: any) {
            set({ error: error.message, loading: false });
            throw error;
          }
        },
        
        // 设置当前项目
        setCurrentProject: (project) => {
          set({ currentProject: project });
        },
        
        // 清除错误
        clearError: () => {
          set({ error: null });
        },
      }),
      {
        name: 'project-storage',
        partialize: (state) => ({ 
          currentProject: state.currentProject 
        }),
      }
    ),
    { name: 'ProjectStore' }
  )
);
```

#### 4.1.2 UI Store

```typescript
// stores/uiStore.ts
import { create } from 'zustand';
import { devtools, persist } from 'zustand/middleware';

interface UIState {
  // 主题
  theme: 'light' | 'dark';
  setTheme: (theme: 'light' | 'dark') => void;
  
  // 侧边栏
  sidebarCollapsed: boolean;
  toggleSidebar: () => void;
  
  // AI面板
  aiPanelCollapsed: boolean;
  toggleAIPanel: () => void;
  
  // Toast通知
  toasts: Toast[];
  addToast: (toast: Omit<Toast, 'id'>) => void;
  removeToast: (id: string) => void;
  
  // 模态框
  modals: Record<string, boolean>;
  openModal: (key: string) => void;
  closeModal: (key: string) => void;
}

export const useUIStore = create<UIState>()(
  devtools(
    persist(
      (set, get) => ({
        // 初始状态
        theme: 'light',
        sidebarCollapsed: false,
        aiPanelCollapsed: false,
        toasts: [],
        modals: {},
        
        // 设置主题
        setTheme: (theme) => {
          set({ theme });
          document.documentElement.classList.toggle('dark', theme === 'dark');
        },
        
        // 切换侧边栏
        toggleSidebar: () => {
          set({ sidebarCollapsed: !get().sidebarCollapsed });
        },
        
        // 切换AI面板
        toggleAIPanel: () => {
          set({ aiPanelCollapsed: !get().aiPanelCollapsed });
        },
        
        // 添加Toast
        addToast: (toast) => {
          const id = Date.now().toString();
          set({ toasts: [...get().toasts, { ...toast, id }] });
          
          // 自动移除
          setTimeout(() => {
            get().removeToast(id);
          }, toast.duration || 3000);
        },
        
        // 移除Toast
        removeToast: (id) => {
          set({ toasts: get().toasts.filter(t => t.id !== id) });
        },
        
        // 打开模态框
        openModal: (key) => {
          set({ modals: { ...get().modals, [key]: true } });
        },
        
        // 关闭模态框
        closeModal: (key) => {
          set({ modals: { ...get().modals, [key]: false } });
        },
      }),
      {
        name: 'ui-storage',
        partialize: (state) => ({ 
          theme: state.theme,
          sidebarCollapsed: state.sidebarCollapsed,
        }),
      }
    ),
    { name: 'UIStore' }
  )
);
```

### 4.2 数据流设计

#### 4.2.1 项目详情页数据流

```
用户操作
  ↓
组件事件处理
  ↓
Store Action
  ↓
Service层（API调用）
  ↓
后端API
  ↓
返回数据
  ↓
更新Store状态
  ↓
组件自动重新渲染
```

#### 4.2.2 AI生成数据流

```
用户点击生成按钮
  ↓
收集参数和参考内容
  ↓
调用AI Service
  ↓
发送请求到后端
  ↓
后端调用AI API
  ↓
流式返回数据（SSE）
  ↓
前端实时接收并更新UI
  ↓
用户可以暂停/继续/重新生成
```

### 4.3 自定义Hooks

#### 4.3.1 useProject

```typescript
// hooks/useProject.ts
export const useProject = (projectId?: number) => {
  const { 
    currentProject, 
    loading, 
    error, 
    fetchProject,
    updateProject,
  } = useProjectStore();
  
  useEffect(() => {
    if (projectId) {
      fetchProject(projectId);
    }
  }, [projectId, fetchProject]);
  
  return {
    project: currentProject,
    loading,
    error,
    updateProject,
  };
};
```

#### 4.3.2 useAI

```typescript
// hooks/useAI.ts
export const useAI = () => {
  const [isGenerating, setIsGenerating] = useState(false);
  const [progress, setProgress] = useState(0);
  const [error, setError] = useState<string | null>(null);
  const addToast = useUIStore(state => state.addToast);
  
  const generateContent = async (
    type: AIType,
    params: GenerateParams,
    onProgress?: (chunk: string) => void
  ) => {
    setIsGenerating(true);
    setProgress(0);
    setError(null);
    
    try {
      const response = await aiService.generate(type, params, (chunk) => {
        if (onProgress) {
          onProgress(chunk);
        }
        setProgress(prev => prev + chunk.length);
      });
      
      addToast({
        type: 'success',
        message: '生成成功',
      });
      
      return response;
    } catch (err: any) {
      setError(err.message);
      addToast({
        type: 'error',
        message: `生成失败: ${err.message}`,
      });
      throw err;
    } finally {
      setIsGenerating(false);
    }
  };
  
  return {
    isGenerating,
    progress,
    error,
    generateContent,
  };
};
```

#### 4.3.3 useDebounce

```typescript
// hooks/useDebounce.ts
export const useDebounce = <T>(value: T, delay: number = 300): T => {
  const [debouncedValue, setDebouncedValue] = useState<T>(value);
  
  useEffect(() => {
    const handler = setTimeout(() => {
      setDebouncedValue(value);
    }, delay);
    
    return () => {
      clearTimeout(handler);
    };
  }, [value, delay]);
  
  return debouncedValue;
};
```

#### 4.3.4 useLocalStorage

```typescript
// hooks/useLocalStorage.ts
export const useLocalStorage = <T>(
  key: string,
  initialValue: T
): [T, (value: T | ((val: T) => T)) => void] => {
  const [storedValue, setStoredValue] = useState<T>(() => {
    try {
      const item = window.localStorage.getItem(key);
      return item ? JSON.parse(item) : initialValue;
    } catch (error) {
      return initialValue;
    }
  });
  
  const setValue = (value: T | ((val: T) => T)) => {
    try {
      const valueToStore = value instanceof Function 
        ? value(storedValue) 
        : value;
      setStoredValue(valueToStore);
      window.localStorage.setItem(key, JSON.stringify(valueToStore));
    } catch (error) {
      console.error(error);
    }
  };
  
  return [storedValue, setValue];
};
```

#### 4.3.5 useTheme

```typescript
// hooks/useTheme.ts
export const useTheme = () => {
  const { theme, setTheme } = useUIStore();
  
  useEffect(() => {
    // 应用主题
    document.documentElement.classList.toggle('dark', theme === 'dark');
  }, [theme]);
  
  const toggleTheme = () => {
    setTheme(theme === 'light' ? 'dark' : 'light');
  };
  
  return { theme, setTheme, toggleTheme };
};
```

---

## 5. API接口设计

### 5.1 API配置

```typescript
// services/api.ts
import axios, { AxiosInstance, AxiosError, InternalAxiosRequestConfig } from 'axios';

// API基础配置
const BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';

// 创建Axios实例
const api: AxiosInstance = axios.create({
  baseURL: BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// 请求拦截器
api.interceptors.request.use(
  (config: InternalAxiosRequestConfig) => {
    // 可以在这里添加token等认证信息
    // const token = localStorage.getItem('token');
    // if (token) {
    //   config.headers.Authorization = `Bearer ${token}`;
    // }
    return config;
  },
  (error: AxiosError) => {
    return Promise.reject(error);
  }
);

// 响应拦截器
api.interceptors.response.use(
  (response) => {
    return response.data;
  },
  (error: AxiosError) => {
    // 统一错误处理
    if (error.response) {
      // 服务器返回错误
      const { status, data } = error.response as any;
      
      switch (status) {
        case 400:
          console.error('请求参数错误:', data);
          break;
        case 401:
          console.error('未授权:', data);
          break;
        case 403:
          console.error('禁止访问:', data);
          break;
        case 404:
          console.error('资源不存在:', data);
          break;
        case 500:
          console.error('服务器错误:', data);
          break;
        default:
          console.error('未知错误:', data);
      }
      
      return Promise.reject(error);
    } else if (error.request) {
      // 请求已发送但没有收到响应
      console.error('网络错误:', error.message);
      return Promise.reject(error);
    } else {
      // 请求配置错误
      console.error('请求配置错误:', error.message);
      return Promise.reject(error);
    }
  }
);

export default api;
```

### 5.2 Service层

#### 5.2.1 ProjectService

```typescript
// services/projectService.ts
import api from './api';
import type { Project, CreateProjectData, UpdateProjectData, QueryParams } from '@/types';

export const projectService = {
  /**
   * 获取项目列表
   */
  getProjects: (params?: QueryParams) => 
    api.get<PaginatedResponse<Project>>('/api/v1/projects', { params }),
  
  /**
   * 获取项目详情
   */
  getProject: (id: number) => 
    api.get<Project>(`/api/v1/projects/${id}`),
  
  /**
   * 创建项目
   */
  createProject: (data: CreateProjectData) => 
    api.post<Project>('/api/v1/projects', data),
  
  /**
   * 更新项目
   */
  updateProject: (id: number, data: UpdateProjectData) => 
    api.put<Project>(`/api/v1/projects/${id}`, data),
  
  /**
   * 删除项目
   */
  deleteProject: (id: number) => 
    api.delete(`/api/v1/projects/${id}`),
};
```

#### 5.2.2 AIService

```typescript
// services/aiService.ts
import api from './api';
import type { 
  ChatMessage, 
  GenerateParams, 
  AIResponse,
  InspirationParams,
  InspirationResponse 
} from '@/types';

export const aiService = {
  /**
   * AI对话
   */
  chat: (sessionId: number, message: string) => 
    api.post<ChatMessage>(`/api/v1/ai/chat/${sessionId}/messages`, { content: message }),
  
  /**
   * 流式AI对话
   */
  chatStream: (sessionId: number, message: string, onChunk: (chunk: string) => void) => {
    const eventSource = new EventSource(
      `/api/v1/ai/chat/stream?session_id=${sessionId}&message=${encodeURIComponent(message)}`
    );
    
    eventSource.onmessage = (event) => {
      const data = JSON.parse(event.data);
      if (data.type === 'chunk') {
        onChunk(data.content);
      } else if (data.type === 'done') {
        eventSource.close();
      }
    };
    
    return eventSource;
  },
  
  /**
   * 灵感生成
   */
  generateInspiration: (params: InspirationParams) => 
    api.post<InspirationResponse>('/api/v1/ai/inspiration', params),
  
  /**
   * 世界观生成
   */
  generateWorldview: (projectId: number, params: GenerateParams) => 
    api.post<AIResponse>(`/api/v1/projects/${projectId}/ai/generate/worldview`, params),
  
  /**
   * 角色生成
   */
  generateCharacter: (projectId: number, params: GenerateParams) => 
    api.post<AIResponse>(`/api/v1/projects/${projectId}/ai/generate/character`, params),
  
  /**
   * 大纲生成
   */
  generateOutline: (projectId: number, params: GenerateParams) => 
    api.post<AIResponse>(`/api/v1/projects/${projectId}/ai/generate/outline`, params),
  
  /**
   * 细纲生成
   */
  generateDetailedOutline: (projectId: number, params: GenerateParams) => 
    api.post<AIResponse>(`/api/v1/projects/${projectId}/ai/generate/detailed-outline`, params),
  
  /**
   * 章节生成
   */
  generateChapter: (projectId: number, params: GenerateParams, onChunk: (chunk: string) => void) => {
    const eventSource = new EventSource(
      `/api/v1/projects/${projectId}/ai/generate/chapter/stream`
    );
    
    eventSource.onmessage = (event) => {
      const data = JSON.parse(event.data);
      if (data.type === 'chunk') {
        onChunk(data.content);
      } else if (data.type === 'done') {
        eventSource.close();
      }
    };
    
    return eventSource;
  },
  
  /**
   * AI润色
   */
  polish: (content: string, style: string) => 
    api.post<AIResponse>('/api/v1/ai/polish', { content, style }),
  
  /**
   * 获取模型列表
   */
  getModels: (apiConfigId: number) => 
    api.get<string[]>(`/api/v1/ai/configs/${apiConfigId}/models`),
};
```

### 5.3 类型定义

```typescript
// types/project.ts
export interface Project {
  id: number;
  name: string;
  theme: string;
  genre: string;
  description: string;
  created_at: string;
  updated_at: string;
}

export interface CreateProjectData {
  name: string;
  theme?: string;
  genre?: string;
  description?: string;
}

export interface UpdateProjectData {
  name?: string;
  theme?: string;
  genre?: string;
  description?: string;
}

export interface QueryParams {
  page?: number;
  page_size?: number;
  sort_by?: string;
  sort_order?: 'asc' | 'desc';
  search?: string;
  genre?: string;
}

export interface PaginatedResponse<T> {
  items: T[];
  total: number;
  page: number;
  page_size: number;
  total_pages: number;
}
```

```typescript
// types/ai.ts
export interface ChatMessage {
  id: number;
  session_id: number;
  role: 'user' | 'assistant' | 'system';
  content: string;
  created_at: string;
}

export interface GenerateParams {
  reference_ids?: number[];
  length?: number;
  style?: string;
  temperature?: number;
}

export interface AIResponse {
  content: string;
  usage?: {
    prompt_tokens: number;
    completion_tokens: number;
    total_tokens: number;
  };
}

export interface InspirationParams {
  keywords: string[];
  count: number;
  style: string;
}

export interface InspirationResponse {
  items: Array<{
    title: string;
    content: string;
    tags: string[];
  }>;
}
```

---

## 6. 性能优化方案

### 6.1 加载性能优化

#### 6.1.1 代码分割

使用React.lazy和Suspense进行路由级别的代码分割：

```typescript
// App.tsx
import { lazy, Suspense } from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';

// 懒加载页面组件
const Home = lazy(() => import('./pages/Home'));
const Project = lazy(() => import('./pages/Project'));
const AIChat = lazy(() => import('./pages/AIChat'));
const Settings = lazy(() => import('./pages/Settings'));

function App() {
  return (
    <BrowserRouter>
      <Suspense fallback={<Loading />}>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/project/:projectId/*" element={<Project />} />
          <Route path="/ai/chat" element={<AIChat />} />
          <Route path="/settings" element={<Settings />} />
        </Routes>
      </Suspense>
    </BrowserRouter>
  );
}
```

#### 6.1.2 组件懒加载

对于大型组件（如富文本编辑器、图表等），使用动态导入：

```typescript
// 懒加载Tiptap编辑器
const ChapterEditor = lazy(() => import('./components/features/chapter/ChapterEditor'));

// 懒加载D3.js图表
const RelationshipGraph = lazy(() => import('./components/features/character/RelationshipGraph'));
```

#### 6.1.3 图片优化

- 使用WebP格式
- 实现图片懒加载
- 使用响应式图片

```typescript
// components/common/OptimizedImage.tsx
import { useState, useRef, useEffect } from 'react';

interface OptimizedImageProps {
  src: string;
  alt: string;
  className?: string;
  loading?: 'lazy' | 'eager';
}

export const OptimizedImage: React.FC<OptimizedImageProps> = ({
  src,
  alt,
  className,
  loading = 'lazy',
}) => {
  const [isLoaded, setIsLoaded] = useState(false);
  const imgRef = useRef<HTMLImageElement>(null);
  
  useEffect(() => {
    if (imgRef.current && imgRef.current.complete) {
      setIsLoaded(true);
    }
  }, []);
  
  return (
    <img
      ref={imgRef}
      src={src}
      alt={alt}
      className={className}
      loading={loading}
      onLoad={() => setIsLoaded(true)}
      style={{ opacity: isLoaded ? 1 : 0, transition: 'opacity 0.3s' }}
    />
  );
};
```

#### 6.1.4 预加载关键资源

```html
<!-- public/index.html -->
<link rel="preload" href="/fonts/inter.woff2" as="font" type="font/woff2" crossorigin />
<link rel="preload" href="/logo.png" as="image" />
```

### 6.2 渲染性能优化

#### 6.2.1 虚拟滚动

对于长列表（如项目列表、角色列表），使用react-window实现虚拟滚动：

```typescript
// components/common/VirtualList.tsx
import { FixedSizeList as List } from 'react-window';
import AutoSizer from 'react-virtualized-auto-sizer';

interface VirtualListProps<T> {
  items: T[];
  itemHeight: number;
  renderItem: (item: T, index: number) => React.ReactNode;
}

export function VirtualList<T>({ items, itemHeight, renderItem }: VirtualListProps<T>) {
  const Row = ({ index, style }: { index: number; style: React.CSSProperties }) => (
    <div style={style}>
      {renderItem(items[index], index)}
    </div>
  );
  
  return (
    <AutoSizer>
      {({ height, width }) => (
        <List
          height={height}
          width={width}
          itemCount={items.length}
          itemSize={itemHeight}
        >
          {Row}
        </List>
      )}
    </AutoSizer>
  );
}
```

#### 6.2.2 防抖节流

对于频繁操作（如搜索、输入），使用防抖和节流：

```typescript
// hooks/useDebounce.ts
import { useState, useEffect } from 'react';

export function useDebounce<T>(value: T, delay: number = 300): T {
  const [debouncedValue, setDebouncedValue] = useState<T>(value);
  
  useEffect(() => {
    const handler = setTimeout(() => {
      setDebouncedValue(value);
    }, delay);
    
    return () => {
      clearTimeout(handler);
    };
  }, [value, delay]);
  
  return debouncedValue;
}

// 使用示例
function SearchInput() {
  const [searchTerm, setSearchTerm] = useState('');
  const debouncedSearchTerm = useDebounce(searchTerm, 300);
  
  useEffect(() => {
    // 使用防抖后的搜索词执行搜索
    if (debouncedSearchTerm) {
      performSearch(debouncedSearchTerm);
    }
  }, [debouncedSearchTerm]);
  
  return (
    <input
      type="text"
      value={searchTerm}
      onChange={(e) => setSearchTerm(e.target.value)}
      placeholder="搜索..."
    />
  );
}
```

#### 6.2.3 React.memo优化

对于纯展示组件，使用React.memo避免不必要的重渲染：

```typescript
// components/features/project/ProjectCard.tsx
import React from 'react';

interface ProjectCardProps {
  project: Project;
  onEdit: (id: number) => void;
  onDelete: (id: number) => void;
}

export const ProjectCard = React.memo<ProjectCardProps>(({ project, onEdit, onDelete }) => {
  return (
    <Card className="project-card">
      <CardHeader>
        <CardTitle>{project.name}</CardTitle>
      </CardHeader>
      <CardContent>
        <p>{project.description}</p>
      </CardContent>
      <CardFooter>
        <Button onClick={() => onEdit(project.id)}>编辑</Button>
        <Button variant="destructive" onClick={() => onDelete(project.id)}>删除</Button>
      </CardFooter>
    </Card>
  );
});

ProjectCard.displayName = 'ProjectCard';
```

#### 6.2.4 useMemo和useCallback

使用useMemo缓存计算结果，使用useCallback缓存函数：

```typescript
function ProjectList({ projects }: { projects: Project[] }) {
  // 使用useMemo缓存过滤后的项目列表
  const filteredProjects = useMemo(() => {
    return projects.filter(p => p.genre === '玄幻');
  }, [projects]);
  
  // 使用useCallback缓存事件处理函数
  const handleEdit = useCallback((id: number) => {
    console.log('编辑项目:', id);
  }, []);
  
  const handleDelete = useCallback((id: number) => {
    console.log('删除项目:', id);
  }, []);
  
  return (
    <div>
      {filteredProjects.map(project => (
        <ProjectCard
          key={project.id}
          project={project}
          onEdit={handleEdit}
          onDelete={handleDelete}
        />
      ))}
    </div>
  );
}
```

### 6.3 用户体验优化

#### 6.3.1 骨架屏

```typescript
// components/common/Skeleton.tsx
interface SkeletonProps {
  className?: string;
}

export const Skeleton: React.FC<SkeletonProps> = ({ className }) => {
  return (
    <div className={`animate-pulse bg-gray-200 rounded ${className}`} />
  );
};

// 使用示例
function ProjectListSkeleton() {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      {[...Array(6)].map((_, i) => (
        <Card key={i}>
          <Skeleton className="h-48 w-full" />
          <div className="p-4 space-y-2">
            <Skeleton className="h-4 w-3/4" />
            <Skeleton className="h-4 w-1/2" />
          </div>
        </Card>
      ))}
    </div>
  );
}
```

#### 6.3.2 进度提示

```typescript
// components/common/ProgressBar.tsx
interface ProgressBarProps {
  progress: number;
  label?: string;
}

export const ProgressBar: React.FC<ProgressBarProps> = ({ progress, label }) => {
  return (
    <div className="w-full">
      {label && <div className="text-sm mb-1">{label}</div>}
      <div className="w-full bg-gray-200 rounded-full h-2.5">
        <div
          className="bg-blue-600 h-2.5 rounded-full transition-all duration-300"
          style={{ width: `${progress}%` }}
        />
      </div>
    </div>
  );
};
```

#### 6.3.3 错误边界

```typescript
// components/common/ErrorBoundary.tsx
import React, { Component, ErrorInfo, ReactNode } from 'react';

interface ErrorBoundaryProps {
  children: ReactNode;
  fallback?: ReactNode;
}

interface ErrorBoundaryState {
  hasError: boolean;
  error: Error | null;
}

export class ErrorBoundary extends Component<ErrorBoundaryProps, ErrorBoundaryState> {
  constructor(props: ErrorBoundaryProps) {
    super(props);
    this.state = { hasError: false, error: null };
  }
  
  static getDerivedStateFromError(error: Error): ErrorBoundaryState {
    return { hasError: true, error };
  }
  
  componentDidCatch(error: Error, errorInfo: ErrorInfo) {
    console.error('ErrorBoundary caught an error:', error, errorInfo);
  }
  
  render() {
    if (this.state.hasError) {
      return this.props.fallback || (
        <div className="error-boundary p-4 bg-red-50 border border-red-200 rounded">
          <h2 className="text-lg font-semibold text-red-800">出错了</h2>
          <p className="text-red-600">{this.state.error?.message}</p>
          <button
            onClick={() => window.location.reload()}
            className="mt-2 px-4 py-2 bg-red-600 text-white rounded hover:bg-red-700"
          >
            刷新页面
          </button>
        </div>
      );
    }
    
    return this.props.children;
  }
}
```

---

## 7. 测试方案

### 7.1 单元测试

使用Vitest和React Testing Library进行单元测试。

#### 7.1.1 组件测试示例

```typescript
// tests/unit/components/ProjectCard.test.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import { describe, it, expect, vi } from 'vitest';
import { ProjectCard } from '@/components/features/project/ProjectCard';

describe('ProjectCard', () => {
  const mockProject = {
    id: 1,
    name: '测试项目',
    theme: '修仙',
    genre: '玄幻',
    description: '这是一个测试项目',
    created_at: '2026-01-18T00:00:00Z',
    updated_at: '2026-01-18T00:00:00Z',
  };
  
  it('应该正确渲染项目信息', () => {
    render(
      <ProjectCard
        project={mockProject}
        onEdit={vi.fn()}
        onDelete={vi.fn()}
      />
    );
    
    expect(screen.getByText('测试项目')).toBeInTheDocument();
    expect(screen.getByText('这是一个测试项目')).toBeInTheDocument();
  });
  
  it('点击编辑按钮应该调用onEdit', () => {
    const onEdit = vi.fn();
    render(
      <ProjectCard
        project={mockProject}
        onEdit={onEdit}
        onDelete={vi.fn()}
      />
    );
    
    fireEvent.click(screen.getByText('编辑'));
    expect(onEdit).toHaveBeenCalledWith(1);
  });
  
  it('点击删除按钮应该调用onDelete', () => {
    const onDelete = vi.fn();
    render(
      <ProjectCard
        project={mockProject}
        onEdit={vi.fn()}
        onDelete={onDelete}
      />
    );
    
    fireEvent.click(screen.getByText('删除'));
    expect(onDelete).toHaveBeenCalledWith(1);
  });
});
```

#### 7.1.2 Hook测试示例

```typescript
// tests/unit/hooks/useProject.test.ts
import { renderHook, act, waitFor } from '@testing-library/react';
import { describe, it, expect, beforeEach, vi } from 'vitest';
import { useProjectStore } from '@/stores/projectStore';
import * as projectService from '@/services/projectService';

// Mock API服务
vi.mock('@/services/projectService');

describe('useProjectStore', () => {
  beforeEach(() => {
    // 重置store
    useProjectStore.setState({
      projects: [],
      currentProject: null,
      loading: false,
      error: null,
    });
  });
  
  it('应该成功获取项目列表', async () => {
    const mockProjects = [
      { id: 1, name: '项目1', theme: '修仙', genre: '玄幻', description: '', created_at: '', updated_at: '' },
    ];
    
    vi.mocked(projectService.projectService.getProjects).mockResolvedValue({
      data: { items: mockProjects, total: 1, page: 1, page_size: 20, total_pages: 1 },
    });
    
    const { result } = renderHook(() => useProjectStore());
    
    await act(async () => {
      await result.current.fetchProjects();
    });
    
    expect(result.current.projects).toEqual(mockProjects);
    expect(result.current.loading).toBe(false);
  });
  
  it('应该成功创建项目', async () => {
    const newProject = { id: 2, name: '新项目', theme: '修仙', genre: '玄幻', description: '', created_at: '', updated_at: '' };
    
    vi.mocked(projectService.projectService.createProject).mockResolvedValue({
      data: newProject,
    });
    
    const { result } = renderHook(() => useProjectStore());
    
    await act(async () => {
      await result.current.createProject({ name: '新项目' });
    });
    
    expect(result.current.projects).toContainEqual(newProject);
  });
});
```

### 7.2 集成测试

测试多个组件之间的交互。

```typescript
// tests/integration/ProjectList.test.tsx
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { describe, it, expect, vi } from 'vitest';
import { BrowserRouter } from 'react-router-dom';
import ProjectList from '@/pages/Home';

// Mock API
vi.mock('@/services/projectService', () => ({
  projectService: {
    getProjects: vi.fn().mockResolvedValue({
      data: {
        items: [
          { id: 1, name: '项目1', theme: '修仙', genre: '玄幻', description: '', created_at: '', updated_at: '' },
        ],
        total: 1,
        page: 1,
        page_size: 20,
        total_pages: 1,
      },
    }),
    createProject: vi.fn().mockResolvedValue({
      data: { id: 2, name: '新项目', theme: '修仙', genre: '玄幻', description: '', created_at: '', updated_at: '' },
    }),
    deleteProject: vi.fn().mockResolvedValue({}),
  },
}));

describe('ProjectList 集成测试', () => {
  it('应该显示项目列表', async () => {
    render(
      <BrowserRouter>
        <ProjectList />
      </BrowserRouter>
    );
    
    await waitFor(() => {
      expect(screen.getByText('项目1')).toBeInTheDocument();
    });
  });
  
  it('应该能够创建新项目', async () => {
    render(
      <BrowserRouter>
        <ProjectList />
      </BrowserRouter>
    );
    
    // 点击创建按钮
    fireEvent.click(screen.getByText('创建新项目'));
    
    // 填写表单
    fireEvent.change(screen.getByLabelText('项目名称'), {
      target: { value: '新项目' },
    });
    
    // 提交表单
    fireEvent.click(screen.getByText('创建'));
    
    await waitFor(() => {
      expect(screen.getByText('新项目')).toBeInTheDocument();
    });
  });
});
```

### 7.3 E2E测试

使用Playwright进行端到端测试。

```typescript
// tests/e2e/project.spec.ts
import { test, expect } from '@playwright/test';

test.describe('项目管理', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
  });
  
  test('应该能够创建新项目', async ({ page }) => {
    // 点击创建按钮
    await page.click('button:has-text("创建新项目")');
    
    // 填写表单
    await page.fill('input[name="name"]', '测试项目');
    await page.fill('input[name="theme"]', '修仙');
    await page.selectOption('select[name="genre"]', '玄幻');
    await page.fill('textarea[name="description"]', '这是一个测试项目');
    
    // 提交表单
    await page.click('button:has-text("创建")');
    
    // 验证项目已创建
    await expect(page.locator('text=测试项目')).toBeVisible();
  });
  
  test('应该能够编辑项目', async ({ page }) => {
    // 点击项目卡片
    await page.click('.project-card:first-child');
    
    // 点击编辑按钮
    await page.click('button:has-text("编辑")');
    
    // 修改项目名称
    await page.fill('input[name="name"]', '修改后的项目名称');
    
    // 保存
    await page.click('button:has-text("保存")');
    
    // 验证修改成功
    await expect(page.locator('text=修改后的项目名称')).toBeVisible();
  });
  
  test('应该能够删除项目', async ({ page }) => {
    // 点击项目卡片上的删除按钮
    await page.click('.project-card:first-child button:has-text("删除")');
    
    // 确认删除
    await page.click('button:has-text("确认")');
    
    // 验证项目已删除
    await expect(page.locator('.project-card')).toHaveCount(0);
  });
});
```

---

## 8. 部署方案

### 8.1 构建配置

#### 8.1.1 Vite配置

```typescript
// vite.config.ts
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import path from 'path';

export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),
    },
  },
  server: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
    },
  },
  build: {
    outDir: 'dist',
    sourcemap: true,
    rollupOptions: {
      output: {
        manualChunks: {
          vendor: ['react', 'react-dom', 'react-router-dom'],
          ui: ['@radix-ui/react-dialog', '@radix-ui/react-dropdown-menu'],
          editor: ['@tiptap/react', '@tiptap/starter-kit'],
        },
      },
    },
  },
});
```

#### 8.1.2 环境变量

```bash
# .env.development
VITE_API_BASE_URL=http://localhost:8000

# .env.production
VITE_API_BASE_URL=https://api.example.com
```

### 8.2 构建命令

```json
// package.json
{
  "scripts": {
    "dev": "vite",
    "build": "tsc && vite build",
    "preview": "vite preview",
    "lint": "eslint . --ext ts,tsx --report-unused-disable-directives --max-warnings 0",
    "format": "prettier --write \"src/**/*.{ts,tsx,json,css,md}\"",
    "test": "vitest",
    "test:ui": "vitest --ui",
    "test:e2e": "playwright test",
    "type-check": "tsc --noEmit"
  }
}
```

### 8.3 本地开发和构建

#### 8.3.1 开发模式

```bash
# 安装依赖
npm install

# 启动开发服务器
npm run dev

# 访问应用
# 打开浏览器访问 http://localhost:3000
```

#### 8.3.2 生产构建

```bash
# 构建生产版本
npm run build

# 构建结果将输出到 dist 目录
```

#### 8.3.3 预览构建结果

```bash
# 预览生产构建
npm run preview

# 访问应用
# 打开浏览器访问 http://localhost:4173
```

### 8.4 静态文件部署

构建完成后，`dist` 目录包含所有静态文件，可以部署到任何静态文件服务器：

#### 8.4.1 Nginx部署

```nginx
server {
    listen 80;
    server_name your-domain.com;
    root /path/to/dist;
    index index.html;

    # SPA路由支持
    location / {
        try_files $uri $uri/ /index.html;
    }

    # API代理
    location /api {
        proxy_pass http://backend-server:8000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }

    # 静态资源缓存
    location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg|woff|woff2|ttf|eot)$ {
        expires 1y;
        add_header Cache-Control "public, immutable";
    }
}
```

#### 8.4.2 Apache部署

```apache
<VirtualHost *:80>
    ServerName your-domain.com
    DocumentRoot /path/to/dist
    
    <Directory /path/to/dist>
        RewriteEngine On
        RewriteBase /
        RewriteRule ^index\.html$ - [L]
        RewriteCond %{REQUEST_FILENAME} !-f
        RewriteCond %{REQUEST_FILENAME} !-d
        RewriteRule . /index.html [L]
    </Directory>
</VirtualHost>
```

#### 8.4.3 使用简单HTTP服务器

```bash
# 使用Python
python -m http.server 8000 --directory dist

# 使用Node.js http-server
npx http-server dist -p 8000
```

---

## 9. 开发规范

### 9.1 代码规范

#### 9.1.1 命名规范

- **组件名**：PascalCase（如`ProjectCard`）
- **文件名**：PascalCase（组件）或camelCase（工具函数）
- **变量名**：camelCase（如`projectId`）
- **常量名**：UPPER_SNAKE_CASE（如`API_BASE_URL`）
- **类型名**：PascalCase（如`Project`）

#### 9.1.2 注释规范

```typescript
/**
 * 项目卡片组件
 * 
 * @param project - 项目数据
 * @param onEdit - 编辑回调函数
 * @param onDelete - 删除回调函数
 */
export const ProjectCard: React.FC<ProjectCardProps> = ({ 
  project, 
  onEdit, 
  onDelete 
}) => {
  // 组件实现
};
```

#### 9.1.3 组件规范

- 使用函数式组件 + Hooks
- 组件文件按功能组织
- 使用TypeScript类型定义
- 使用React.memo优化性能

```typescript
// 组件模板
import React, { useState, useEffect } from 'react';
import { useProjectStore } from '@/stores/projectStore';

interface ComponentProps {
  // Props定义
}

/**
 * 组件描述
 */
export const Component: React.FC<ComponentProps> = ({ }) => {
  // 状态
  const [state, setState] = useState();
  
  // Store
  const { data, action } = useProjectStore();
  
  // 副作用
  useEffect(() => {
    // 副作用逻辑
  }, []);
  
  // 事件处理
  const handleEvent = () => {
    // 事件处理逻辑
  };
  
  return (
    <div>
      {/* JSX */}
    </div>
  );
};

export default Component;
```

### 9.2 Git规范

#### 9.2.1 分支策略

采用GitHub Flow：
- `main`：主分支，始终保持可部署状态
- `develop`：开发分支
- `feature/xxx`：功能分支
- `bugfix/xxx`：修复分支

#### 9.2.2 提交规范

使用Conventional Commits：

```
feat: 添加项目创建功能
fix: 修复项目列表分页问题
docs: 更新API文档
style: 格式化代码
refactor: 重构项目Store
test: 添加项目单元测试
chore: 更新依赖包
```

### 9.3 代码审查

- 每个PR必须经过至少一人审查
- 检查代码质量、性能、安全性
- 确保测试覆盖率
- 确保文档更新

---

## 10. 附录

### 10.1 常见问题

#### 10.1.1 如何处理大量数据？

使用虚拟滚动（react-window）和分页加载。

#### 10.1.2 如何优化富文本编辑器性能？

- 使用虚拟滚动
- 懒加载插件
- 防抖自动保存

#### 10.1.3 如何实现AI流式输出？

使用EventSource或SSE接收流式数据。

### 10.2 参考资源

- [React文档](https://react.dev/)
- [Next.js文档](https://nextjs.org/docs)
- [Zustand文档](https://zustand-demo.pmnd.rs/)
- [shadcn/ui文档](https://ui.shadcn.com/)
- [Tiptap文档](https://tiptap.dev/)
- [Tailwind CSS文档](https://tailwindcss.com/docs)
- [Vitest文档](https://vitest.dev/)
- [Playwright文档](https://playwright.dev/)

### 10.3 更新日志

- **v1.0** (2026-01-18)：初始版本

---

**文档版本**: 1.0
**创建日期**: 2026-01-18
**最后更新**: 2026-01-18
**文档作者**: AI Assistant
**审核状态**: 待审核