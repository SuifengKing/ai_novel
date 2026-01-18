# AI小说创作工具前端 - 开发任务列表

本文档基于技术方案文档 `0004-tech-implementation-plan-frontend.md` 和 PRD `0003-prd-ai-novel-creation-tool-frontend.md` 生成，用于指导前端开发实施。

## Relevant Files

### 项目配置文件
- `frontend/package.json` - 项目依赖和脚本配置
- `frontend/vite.config.ts` - Vite构建配置
- `frontend/tsconfig.json` - TypeScript配置
- `frontend/tailwind.config.js` - Tailwind CSS配置
- `frontend/.eslintrc.js` - ESLint代码规范配置
- `frontend/.prettierrc` - Prettier格式化配置

### 入口文件
- `frontend/src/main.tsx` - 应用入口文件
- `frontend/src/App.tsx` - 根组件
- `frontend/index.html` - HTML模板

### 状态管理
- `frontend/src/stores/projectStore.ts` - 项目状态管理
- `frontend/src/stores/worldviewStore.ts` - 世界观状态管理
- `frontend/src/stores/characterStore.ts` - 角色状态管理
- `frontend/src/stores/sceneStore.ts` - 场景状态管理
- `frontend/src/stores/outlineStore.ts` - 大纲状态管理
- `frontend/src/stores/detailedOutlineStore.ts` - 细纲状态管理
- `frontend/src/stores/chapterStore.ts` - 章节状态管理
- `frontend/src/stores/aiStore.ts` - AI功能状态管理
- `frontend/src/stores/uiStore.ts` - UI状态管理

### API服务层
- `frontend/src/services/api.ts` - Axios实例配置和拦截器
- `frontend/src/services/projectService.ts` - 项目API服务
- `frontend/src/services/worldviewService.ts` - 世界观API服务
- `frontend/src/services/characterService.ts` - 角色API服务
- `frontend/src/services/sceneService.ts` - 场景API服务
- `frontend/src/services/outlineService.ts` - 大纲API服务
- `frontend/src/services/detailedOutlineService.ts` - 细纲API服务
- `frontend/src/services/chapterService.ts` - 章节API服务
- `frontend/src/services/aiService.ts` - AI功能API服务

### 类型定义
- `frontend/src/types/project.ts` - 项目相关类型定义
- `frontend/src/types/worldview.ts` - 世界观相关类型定义
- `frontend/src/types/character.ts` - 角色相关类型定义
- `frontend/src/types/scene.ts` - 场景相关类型定义
- `frontend/src/types/outline.ts` - 大纲相关类型定义
- `frontend/src/types/chapter.ts` - 章节相关类型定义
- `frontend/src/types/ai.ts` - AI相关类型定义
- `frontend/src/types/index.ts` - 类型统一导出

### 通用组件
- `frontend/src/components/common/Button/index.tsx` - 按钮组件
- `frontend/src/components/common/Input/index.tsx` - 输入框组件
- `frontend/src/components/common/Card/index.tsx` - 卡片组件
- `frontend/src/components/common/Modal/index.tsx` - 模态框组件
- `frontend/src/components/common/Toast/index.tsx` - 提示框组件
- `frontend/src/components/common/Loading/index.tsx` - 加载组件
- `frontend/src/components/common/Skeleton/index.tsx` - 骨架屏组件
- `frontend/src/components/common/ProgressBar/index.tsx` - 进度条组件

### 布局组件
- `frontend/src/components/layout/Header/index.tsx` - 顶部导航栏
- `frontend/src/components/layout/Sidebar/index.tsx` - 左侧侧边栏
- `frontend/src/components/layout/Footer/index.tsx` - 底部栏

### 业务组件 - 项目管理
- `frontend/src/components/features/project/ProjectList/index.tsx` - 项目列表组件
- `frontend/src/components/features/project/ProjectCard/index.tsx` - 项目卡片组件
- `frontend/src/components/features/project/ProjectFilter/index.tsx` - 项目筛选器
- `frontend/src/components/features/project/CreateProjectModal/index.tsx` - 创建项目模态框

### 业务组件 - 世界观管理
- `frontend/src/components/features/worldview/WorldviewList/index.tsx` - 世界观列表组件
- `frontend/src/components/features/worldview/WorldviewEditor/index.tsx` - 世界观编辑器
- `frontend/src/components/features/worldview/TabView/index.tsx` - 标签页视图
- `frontend/src/components/features/worldview/VersionSwitcher/index.tsx` - 版本切换器

### 业务组件 - 角色管理
- `frontend/src/components/features/character/CharacterList/index.tsx` - 角色列表组件
- `frontend/src/components/features/character/CharacterCard/index.tsx` - 角色卡片组件
- `frontend/src/components/features/character/CharacterEditor/index.tsx` - 角色编辑器
- `frontend/src/components/features/character/RelationshipGraph/index.tsx` - 人物关系网络图

### 业务组件 - 场景管理
- `frontend/src/components/features/scene/SceneList/index.tsx` - 场景列表组件
- `frontend/src/components/features/scene/SceneCard/index.tsx` - 场景卡片组件
- `frontend/src/components/features/scene/SceneEditor/index.tsx` - 场景编辑器

### 业务组件 - 大纲管理
- `frontend/src/components/features/outline/OutlineEditor/index.tsx` - 大纲编辑器
- `frontend/src/components/features/outline/TreeView/index.tsx` - 树状视图
- `frontend/src/components/features/outline/TreeNode/index.tsx` - 树节点组件

### 业务组件 - 细纲管理
- `frontend/src/components/features/detailed-outline/DetailedOutlineEditor/index.tsx` - 细纲编辑器
- `frontend/src/components/features/detailed-outline/ChapterSelector/index.tsx` - 章节选择器

### 业务组件 - 章节管理
- `frontend/src/components/features/chapter/ChapterEditor/index.tsx` - 章节编辑器（Tiptap）
- `frontend/src/components/features/chapter/Toolbar/index.tsx` - 工具栏
- `frontend/src/components/features/chapter/WordCount/index.tsx` - 字数统计
- `frontend/src/components/features/chapter/ChapterSelector/index.tsx` - 章节选择器

### 业务组件 - AI功能
- `frontend/src/components/features/ai/AIChat/index.tsx` - AI对话组件
- `frontend/src/components/features/ai/AIChat/ChatInterface/index.tsx` - 对话界面
- `frontend/src/components/features/ai/AIChat/MessageList/index.tsx` - 消息列表
- `frontend/src/components/features/ai/AIChat/InputBox/index.tsx` - 输入框
- `frontend/src/components/features/ai/InspirationGenerator/index.tsx` - 灵感生成器
- `frontend/src/components/features/ai/AIGenerator/index.tsx` - AI生成器通用组件
- `frontend/src/components/features/ai/AIPolish/index.tsx` - AI润色组件

### 页面组件
- `frontend/src/pages/Home/index.tsx` - 首页（项目列表）
- `frontend/src/pages/Project/index.tsx` - 项目详情页布局
- `frontend/src/pages/Project/BasicInfo/index.tsx` - 基础信息页
- `frontend/src/pages/Project/Worldview/index.tsx` - 世界观页
- `frontend/src/pages/Project/Character/index.tsx` - 角色页
- `frontend/src/pages/Project/Scene/index.tsx` - 场景页
- `frontend/src/pages/Project/Outline/index.tsx` - 大纲页
- `frontend/src/pages/Project/DetailedOutline/index.tsx` - 细纲页
- `frontend/src/pages/Project/Chapter/index.tsx` - 章节页
- `frontend/src/pages/Project/Settings/index.tsx` - 项目设置页
- `frontend/src/pages/AIChat/index.tsx` - AI对话页
- `frontend/src/pages/Inspiration/index.tsx` - 灵感生成器页
- `frontend/src/pages/Version/index.tsx` - 历史版本页
- `frontend/src/pages/Settings/index.tsx` - 设置页

### 自定义Hooks
- `frontend/src/hooks/useProject.ts` - 项目相关Hook
- `frontend/src/hooks/useAI.ts` - AI功能Hook
- `frontend/src/hooks/useDebounce.ts` - 防抖Hook
- `frontend/src/hooks/useLocalStorage.ts` - 本地存储Hook
- `frontend/src/hooks/useTheme.ts` - 主题切换Hook
- `frontend/src/hooks/useVersion.ts` - 版本管理Hook

### 工具函数
- `frontend/src/utils/date.ts` - 日期处理工具
- `frontend/src/utils/format.ts` - 格式化工具
- `frontend/src/utils/validation.ts` - 表单验证工具
- `frontend/src/utils/diff.ts` - 版本对比工具
- `frontend/src/utils/export.ts` - 数据导出工具

### 常量配置
- `frontend/src/constants/api.ts` - API端点配置
- `frontend/src/constants/routes.ts` - 路由配置
- `frontend/src/constants/theme.ts` - 主题配置

### 样式文件
- `frontend/src/styles/globals.css` - 全局样式
- `frontend/src/styles/tailwind.css` - Tailwind CSS样式

### 测试文件
- `frontend/tests/unit/components/ProjectCard.test.tsx` - 项目卡片单元测试
- `frontend/tests/unit/hooks/useProject.test.ts` - 项目Hook单元测试
- `frontend/tests/integration/ProjectList.test.tsx` - 项目列表集成测试
- `frontend/tests/e2e/project.spec.ts` - 项目管理E2E测试

### Notes

- 所有代码使用中文注释
- 单元测试应与代码文件放在同一目录下
- 使用 `npm run test` 运行所有测试
- 使用 `npm run test:e2e` 运行E2E测试
- 使用 `npm run lint` 检查代码规范
- 使用 `npm run format` 格式化代码

## Tasks

- [x] 1.0 项目初始化与基础架构搭建
  - [x] 1.1 使用Vite创建React + TypeScript项目脚手架
  - [x] 1.2 安装并配置核心依赖：React 18+、React Router、Zustand、Axios
  - [x] 1.3 安装并配置UI框架：shadcn/ui、Tailwind CSS、Lucide Icons
  - [x] 1.4 安装并配置富文本编辑器：Tiptap及相关扩展
  - [x] 1.5 安装并配置数据可视化库：Recharts、D3.js
  - [x] 1.6 配置Vite构建工具：设置路径别名、代码分割、环境变量
  - [x] 1.7 配置TypeScript：设置严格模式、路径映射
  - [x] 1.8 配置ESLint和Prettier：设置代码规范和格式化规则
  - [x] 1.9 配置Husky和lint-staged：设置Git Hooks
  - [x] 1.10 创建项目目录结构：components、pages、stores、services、hooks、utils、types、constants
  - [x] 1.11 配置环境变量文件：.env.example、.env.development、.env.production
  - [x] 1.12 创建基础HTML模板和全局样式文件

- [ ] 2.0 核心基础设施开发
  - [ ] 2.1 实现Axios实例配置：创建api.ts，配置基础URL、超时、拦截器
  - [ ] 2.2 实现请求拦截器：添加认证信息、请求日志
  - [ ] 2.3 实现响应拦截器：统一错误处理、响应数据转换
  - [ ] 2.4 创建TypeScript类型定义文件：project.ts、worldview.ts、character.ts、scene.ts、outline.ts、chapter.ts、ai.ts
  - [ ] 2.5 实现项目Store（Zustand）：状态、操作、持久化
  - [ ] 2.6 实现世界观Store：状态、操作、持久化
  - [ ] 2.7 实现角色Store：状态、操作、持久化
  - [ ] 2.8 实现场景Store：状态、操作、持久化
  - [ ] 2.9 实现大纲Store：状态、操作、持久化
  - [ ] 2.10 实现细纲Store：状态、操作、持久化
  - [ ] 2.11 实现章节Store：状态、操作、持久化
  - [ ] 2.12 实现AI Store：状态、操作、持久化
  - [ ] 2.13 实现UI Store：主题、侧边栏、Toast、模态框状态管理
  - [ ] 2.14 实现项目Service：getProjects、getProject、createProject、updateProject、deleteProject
  - [ ] 2.15 实现世界观Service：CRUD操作、版本切换
  - [ ] 2.16 实现角色Service：CRUD操作、版本切换
  - [ ] 2.17 实现场景Service：CRUD操作、版本切换
  - [ ] 2.18 实现大纲Service：CRUD操作、版本切换
  - [ ] 2.19 实现细纲Service：CRUD操作、版本切换
  - [ ] 2.20 实现章节Service：CRUD操作、版本切换
  - [ ] 2.21 实现AI Service：对话、灵感生成、内容生成、润色
  - [ ] 2.22 创建通用Button组件：主要、次要、文本、危险、禁用状态
  - [ ] 2.23 创建通用Input组件：默认、聚焦、错误、禁用状态
  - [ ] 2.24 创建通用Card组件：默认、悬浮、选中、拖拽状态
  - [ ] 2.25 创建通用Modal组件：遮罩层、标题栏、内容区、底部操作栏
  - [ ] 2.26 创建通用Toast组件：成功、错误、警告、信息提示
  - [ ] 2.27 创建通用Loading组件：旋转圆圈、进度条、加载文字
  - [ ] 2.28 创建通用Skeleton组件：骨架屏占位
  - [ ] 2.29 创建通用ProgressBar组件：线性、圆形、分段进度条
  - [ ] 2.30 创建Header组件：Logo、导航、帮助、设置按钮
  - [ ] 2.31 创建Sidebar组件：项目导航菜单、折叠/展开功能
  - [ ] 2.32 创建Footer组件：版权信息、链接
  - [ ] 2.33 创建自定义Hook：useProject、useAI、useDebounce、useLocalStorage、useTheme、useVersion
  - [ ] 2.34 创建工具函数：date.ts、format.ts、validation.ts、diff.ts、export.ts
  - [ ] 2.35 创建常量配置：api.ts、routes.ts、theme.ts

- [ ] 3.0 主要功能模块开发
  - [ ] 3.1 实现首页（项目列表页面）
    - [ ] 3.1.1 创建ProjectList组件：项目列表展示、搜索、筛选、排序
    - [ ] 3.1.2 创建ProjectCard组件：项目卡片、悬停效果、操作按钮
    - [ ] 3.1.3 创建ProjectFilter组件：搜索框、类型筛选、排序选项
    - [ ] 3.1.4 创建CreateProjectModal组件：创建项目表单、验证、提交
    - [ ] 3.1.5 实现项目列表分页：分页控件、加载更多
    - [ ] 3.1.6 实现项目批量操作：删除、归档
    - [ ] 3.1.7 实现项目拖拽排序（可选）
    - [ ] 3.1.8 实现项目导出功能
  - [ ] 3.2 实现项目详情页布局
    - [ ] 3.2.1 创建ProjectLayout组件：三栏布局（导航+内容+AI面板）
    - [ ] 3.2.2 创建顶部项目信息栏：项目名称、保存、返回、历史版本按钮
    - [ ] 3.2.3 创建左侧项目菜单：按创作流程排序、高亮当前页、折叠/展开
    - [ ] 3.2.4 创建右侧AI辅助面板：AI生成/润色按钮、快捷操作、进度提示
    - [ ] 3.2.5 实现实时保存功能：防抖、30秒自动保存
    - [ ] 3.2.6 实现面包屑导航
  - [ ] 3.3 实现基础信息页
    - [ ] 3.3.1 创建BasicInfo组件：项目信息表单
    - [ ] 3.3.2 实现表单验证：必填项标识、实时验证
    - [ ] 3.3.3 实现富文本编辑：项目描述
    - [ ] 3.3.4 实现实时保存
  - [ ] 3.4 实现世界观管理功能
    - [ ] 3.4.1 创建WorldviewList组件：世界观列表展示
    - [ ] 3.4.2 创建WorldviewEditor组件：世界观编辑器
    - [ ] 3.4.3 创建TabView组件：时代背景、地理环境、社会结构、文化风俗、内部逻辑规则
    - [ ] 3.4.4 创建VersionSwitcher组件：版本切换、版本对比
    - [ ] 3.4.5 实现富文本编辑：各维度内容编辑
    - [ ] 3.4.6 实现AI生成世界观：参数配置、参考内容选择、流式输出
    - [ ] 3.4.7 实现版本管理：创建新版本、切换版本、版本对比
  - [ ] 3.5 实现角色管理功能
    - [ ] 3.5.1 创建CharacterList组件：角色列表展示、搜索、筛选
    - [ ] 3.5.2 创建CharacterCard组件：角色卡片、头像、基本信息
    - [ ] 3.5.3 创建CharacterEditor组件：角色编辑器、表单验证
    - [ ] 3.5.4 创建RelationshipGraph组件：人物关系网络（D3.js力导向图）
    - [ ] 3.5.5 实现角色搜索和筛选
    - [ ] 3.5.6 实现角色拖拽排序
    - [ ] 3.5.7 实现AI生成角色档案：参数配置、参考内容选择、生成结果编辑
    - [ ] 3.5.8 实现角色导出：Markdown、JSON格式
    - [ ] 3.5.9 实现人物关系网络交互：点击节点查看详情、拖拽节点
  - [ ] 3.6 实现场景管理功能
    - [ ] 3.6.1 创建SceneList组件：场景列表展示、搜索、筛选
    - [ ] 3.6.2 创建SceneCard组件：场景卡片、缩略图、基本信息
    - [ ] 3.6.3 创建SceneEditor组件：场景编辑器、表单验证
    - [ ] 3.6.4 创建SceneTypeSelect组件：场景类型选择
    - [ ] 3.6.5 创建ImageUpload组件：场景图片上传（react-dropzone）
    - [ ] 3.6.6 实现场景分类管理
    - [ ] 3.6.7 实现场景拖拽排序
    - [ ] 3.6.8 实现场景预览：缩略图悬停放大
    - [ ] 3.6.9 实现AI生成场景描述：参数配置、参考内容选择
  - [ ] 3.7 实现大纲管理功能
    - [ ] 3.7.1 创建OutlineEditor组件：大纲编辑器、富文本编辑
    - [ ] 3.7.2 创建TreeView组件：树状视图展示大纲结构
    - [ ] 3.7.3 创建TreeNode组件：树节点、展开/折叠、操作按钮
    - [ ] 3.7.4 创建VersionSwitcher组件：版本切换、版本对比
    - [ ] 3.7.5 实现树状视图交互：展开/折叠动画、拖拽排序（@dnd-kit/core）
    - [ ] 3.7.6 实现章节添加、删除、编辑
    - [ ] 3.7.7 实现AI生成大纲：参数配置、参考内容选择（项目信息、世界观、角色）、树状视图预览
    - [ ] 3.7.8 实现版本对比：并排视图、差异高亮
  - [ ] 3.8 实现细纲管理功能
    - [ ] 3.8.1 创建DetailedOutlineEditor组件：细纲编辑器、富文本编辑
    - [ ] 3.8.2 创建ChapterSelector组件：章节选择器（下拉或列表）
    - [ ] 3.8.3 创建ProgressBar组件：章节进度显示（已完成/总章节数）
    - [ ] 3.8.4 实现章节快速切换
    - [ ] 3.8.5 实现AI生成细纲：参数配置、参考内容选择（大纲、前几章）、流式输出
    - [ ] 3.8.6 实现细纲导出
  - [ ] 3.9 实现章节管理功能
    - [ ] 3.9.1 创建ChapterEditor组件：富文本编辑器（Tiptap）、Markdown支持
    - [ ] 3.9.2 创建Toolbar组件：工具栏（加粗、斜体、标题、列表等）
    - [ ] 3.9.3 创建WordCount组件：字数统计
    - [ ] 3.9.4 创建WritingTime组件：写作时间统计
    - [ ] 3.9.5 创建ChapterSelector组件：章节选择器
    - [ ] 3.9.6 实现编辑器功能：实时预览、全屏模式、夜间模式
    - [ ] 3.9.7 实现自动保存：30秒或离开页面时
    - [ ] 3.9.8 实现快捷键支持：Ctrl+S保存、Ctrl+Z撤销等
    - [ ] 3.9.9 实现AI生成章节：参数配置、参考内容选择（细纲、前几章）、流式输出、暂停/继续、重新生成
    - [ ] 3.9.10 实现AI润色：选中内容润色、全文润色、风格选择、对比视图（react-diff-viewer）、差异高亮、一键应用、撤销/重做
  - [ ] 3.10 实现AI对话功能
    - [ ] 3.10.1 创建ChatInterface组件：对话界面布局
    - [ ] 3.10.2 创建MessageList组件：消息列表、滚动到底部
    - [ ] 3.10.3 创建MessageBubble组件：消息气泡（用户右侧、AI左侧）
    - [ ] 3.10.4 创建InputBox组件：输入框、发送按钮
    - [ ] 3.10.5 创建TemplateSelector组件：对话模板选择（作家、编辑、审稿人等）
    - [ ] 3.10.6 创建SessionList组件：对话历史列表
    - [ ] 3.10.7 创建TypingIndicator组件：打字动画
    - [ ] 3.10.8 实现流式输出：使用EventSource或SSE接收流式数据
    - [ ] 3.10.9 实现Markdown渲染：react-markdown、代码高亮
    - [ ] 3.10.10 实现对话历史持久化
    - [ ] 3.10.11 实现消息操作：复制、删除、重新生成
    - [ ] 3.10.12 实现对话导出
  - [ ] 3.11 实现灵感生成器功能
    - [ ] 3.11.1 创建InputArea组件：想法或关键词输入框
    - [ ] 3.11.2 创建KeywordTags组件：多关键词输入（标签式）
    - [ ] 3.11.3 创建ResultCards组件：生成结果展示（卡片式）
    - [ ] 3.11.4 创建ResultCard组件：单个结果卡片、展开查看详情
    - [ ] 3.11.5 实现生成参数配置：生成数量选择、生成风格选择
    - [ ] 3.11.6 实现结果收藏功能
    - [ ] 3.11.7 实现结果导出功能
    - [ ] 3.11.8 实现一键应用：将结果应用到当前项目
  - [ ] 3.12 实现AI生成器通用功能（世界观/角色/大纲/细纲/章节）
    - [ ] 3.12.1 创建ConfigPanel组件：配置区域、生成参数设置
    - [ ] 3.12.2 创建ReferenceSelector组件：参考内容选择
    - [ ] 3.12.3 创建PreviewPanel组件：生成结果预览
    - [ ] 3.12.4 创建EditPanel组件：生成结果编辑
    - [ ] 3.12.5 实现流式输出：实时接收并更新UI
    - [ ] 3.12.6 实现暂停/继续功能
    - [ ] 3.12.7 实现重新生成功能
    - [ ] 3.12.8 实现部分应用/全部应用功能
  - [ ] 3.13 实现AI润色功能
    - [ ] 3.13.1 创建PolishSelector组件：选中内容润色/全文润色选择
    - [ ] 3.13.2 创建StyleSelector组件：润色风格选择（正式、口语、文艺等）
    - [ ] 3.13.3 创建ComparisonView组件：对比视图（原文 vs 润色后）
    - [ ] 3.13.4 创建DiffViewer组件：差异查看器（react-diff-viewer）
    - [ ] 3.13.5 实现差异高亮显示
    - [ ] 3.13.6 实现一键应用功能
    - [ ] 3.13.7 实现撤销/重做功能

- [ ] 4.0 辅助功能与优化
  - [ ] 4.1 实现历史版本管理功能
    - [ ] 4.1.1 创建VersionList组件：版本列表（时间线设计）
    - [ ] 4.1.2 创建VersionItem组件：版本项、版本信息展示
    - [ ] 4.1.3 创建ContentViewer组件：内容展示区
    - [ ] 4.1.4 创建DiffViewer组件：差异查看器
    - [ ] 4.1.5 创建RestoreButton组件：恢复按钮
    - [ ] 4.1.6 实现版本搜索和筛选
    - [ ] 4.1.7 实现版本对比：并排视图、统一视图、差异高亮
    - [ ] 4.1.8 实现版本切换动画
    - [ ] 4.1.9 实现对比视图滚动同步
    - [ ] 4.1.10 实现一键恢复功能
  - [ ] 4.2 实现设置页面
    - [ ] 4.2.1 创建Settings组件：设置页布局、标签页设计
    - [ ] 4.2.2 创建AIConfig组件：AI服务商列表、API配置表单、模型选择、参数设置
    - [ ] 4.2.3 创建Preferences组件：语言设置、字体设置、编辑器设置、自动保存设置
    - [ ] 4.2.4 创建Shortcuts组件：快捷键列表、快捷键编辑器、恢复默认快捷键
    - [ ] 4.2.5 创建Theme组件：主题选择（亮色、暗色、自动）、主题预览
    - [ ] 4.2.6 创建DataManagement组件：数据导出、数据备份、数据清理
    - [ ] 4.2.7 实现AI服务商配置：添加、编辑、删除、启用/禁用
    - [ ] 4.2.8 实现API配置：URL、Key、模型选择、参数设置（温度、最大token数等）
    - [ ] 4.2.9 实现主题切换：亮色/暗色主题切换、主题持久化
  - [ ] 4.3 实现性能优化
    - [ ] 4.3.1 实现代码分割：使用React.lazy和Suspense进行路由级别代码分割
    - [ ] 4.3.2 实现组件懒加载：懒加载大型组件（富文本编辑器、图表等）
    - [ ] 4.3.3 实现图片优化：WebP格式、图片懒加载、响应式图片
    - [ ] 4.3.4 实现预加载关键资源：字体、Logo等
    - [ ] 4.3.5 实现虚拟滚动：使用react-window实现长列表虚拟滚动
    - [ ] 4.3.6 实现防抖节流：使用useDebounce Hook优化频繁操作（搜索、输入）
    - [ ] 4.3.7 使用React.memo优化纯展示组件
    - [ ] 4.3.8 使用useMemo缓存计算结果
    - [ ] 4.3.9 使用useCallback缓存函数
    - [ ] 4.3.10 实现骨架屏：加载时显示骨架屏占位
    - [ ] 4.3.11 实现进度提示：长时间操作显示进度
    - [ ] 4.3.12 实现错误边界：ErrorBoundary组件捕获错误
  - [ ] 4.4 实现响应式设计
    - [ ] 4.4.1 实现移动端适配：汉堡菜单、抽屉式侧边栏、单列布局
    - [ ] 4.4.2 实现平板适配：可折叠侧边栏、两列布局
    - [ ] 4.4.3 实现桌面端适配：固定侧边栏、三列布局
    - [ ] 4.4.4 实现侧边栏适配：固定宽度、可折叠为图标模式、抽屉式侧边栏
  - [ ] 4.5 实现国际化
    - [ ] 4.5.1 配置i18next：语言包加载、语言切换
    - [ ] 4.5.2 创建中文（简体）语言包：zh-CN.json
    - [ ] 4.5.3 创建中文（繁体）语言包：zh-TW.json
    - [ ] 4.5.4 创建英文语言包：en.json
    - [ ] 4.5.5 实现日期/时间本地化
    - [ ] 4.5.6 实现数字/货币本地化
  - [ ] 4.6 实现可访问性
    - [ ] 4.6.1 实现键盘导航：Tab键、Enter/Space键、Esc键、方向键
    - [ ] 4.6.2 添加ARIA标签：为动态内容添加ARIA标签
    - [ ] 4.6.3 使用语义化HTML标签
    - [ ] 4.6.4 为图片添加Alt文本
    - [ ] 4.6.5 实现焦点管理：模态框打开时管理焦点
    - [ ] 4.6.6 确保颜色对比度符合WCAG 2.1 AA级标准
    - [ ] 4.6.7 支持字体大小调整
    - [ ] 4.6.8 支持高对比度模式
    - [ ] 4.6.9 支持减少动画

- [ ] 5.0 测试与部署
  - [ ] 5.1 编写单元测试
    - [ ] 5.1.1 编写通用组件单元测试：Button、Input、Card、Modal、Toast、Loading、Skeleton、ProgressBar
    - [ ] 5.1.2 编写业务组件单元测试：ProjectCard、CharacterCard、SceneCard、OutlineEditor、ChapterEditor等
    - [ ] 5.1.3 编写自定义Hook单元测试：useProject、useAI、useDebounce、useLocalStorage、useTheme、useVersion
    - [ ] 5.1.4 编写Store单元测试：projectStore、worldviewStore、characterStore、sceneStore、outlineStore、detailedOutlineStore、chapterStore、aiStore、uiStore
    - [ ] 5.1.5 编写工具函数单元测试：date.ts、format.ts、validation.ts、diff.ts、export.ts
    - [ ] 5.1.6 确保核心逻辑100%测试覆盖
  - [ ] 5.2 编写集成测试
    - [ ] 5.2.1 编写项目管理集成测试：项目列表、创建、编辑、删除
    - [ ] 5.2.2 编写内容管理集成测试：世界观、角色、场景、大纲、细纲、章节管理
    - [ ] 5.2.3 编写AI功能集成测试：AI对话、灵感生成、内容生成、润色
    - [ ] 5.2.4 确保关键流程测试覆盖
  - [ ] 5.3 编写E2E测试
    - [ ] 5.3.1 编写项目管理E2E测试：创建项目、编辑项目、删除项目
    - [ ] 5.3.2 编写内容管理E2E测试：世界观、角色、场景、大纲、细纲、章节管理
    - [ ] 5.3.3 编写AI功能E2E测试：AI对话、灵感生成、内容生成、润色
    - [ ] 5.3.4 确保主要用户流程测试覆盖
  - [ ] 5.4 配置测试环境
    - [ ] 5.4.1 配置Vitest测试框架
    - [ ] 5.4.2 配置React Testing Library
    - [ ] 5.4.3 配置Playwright E2E测试
    - [ ] 5.4.4 配置测试覆盖率报告
  - [ ] 5.5 配置生产构建
    - [ ] 5.5.1 配置Vite生产构建：代码分割、压缩、sourcemap
    - [ ] 5.5.2 配置环境变量：开发环境、生产环境
    - [ ] 5.5.3 配置构建脚本：build、preview、lint、format、test
    - [ ] 5.5.4 配置静态资源优化：图片压缩、字体优化
  - [ ] 5.6 部署配置
    - [ ] 5.6.1 配置Nginx部署：静态文件服务、SPA路由支持、API代理
    - [ ] 5.6.2 配置Apache部署：静态文件服务、SPA路由支持
    - [ ] 5.6.3 配置简单HTTP服务器：Python http-server、Node.js http-server
    - [ ] 5.6.4 配置CDN部署（可选）
  - [ ] 5.7 性能优化验证
    - [ ] 5.7.1 运行Lighthouse性能测试：确保性能评分 > 90
    - [ ] 5.7.2 验证首屏加载时间 < 2秒
    - [ ] 5.7.3 验证页面切换时间 < 500ms
    - [ ] 5.7.4 验证AI生成响应时间 < 3秒
  - [ ] 5.8 代码质量验证
    - [ ] 5.8.1 运行ESLint检查：确保无代码规范错误
    - [ ] 5.8.2 运行TypeScript类型检查：确保无类型错误
    - [ ] 5.8.3 运行测试：确保所有测试通过
    - [ ] 5.8.4 验证测试覆盖率 > 80%
  - [ ] 5.9 文档完善
    - [ ] 5.9.1 编写README.md：项目介绍、安装步骤、使用说明
    - [ ] 5.9.2 编写API文档：API端点说明、请求/响应格式
    - [ ] 5.9.3 编写组件文档：组件说明、Props、使用示例
    - [ ] 5.9.4 编写部署文档：部署步骤、配置说明

---

**文档版本**: 1.0
**创建日期**: 2026-01-18
**基于文档**: 0004-tech-implementation-plan-frontend.md、0003-prd-ai-novel-creation-tool-frontend.md
**生成工具**: AI Assistant