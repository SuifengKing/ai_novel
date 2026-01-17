# AI小说创作工具后端 - 任务列表

基于技术方案实现文档（0002-tech-implementation-plan.md）生成的开发任务列表

## Relevant Files

### 项目结构
```
ai_novel_v2/
├── backend/                    # 后端项目
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # FastAPI应用入口
│   │   ├── config.py               # 配置管理
│   │   ├── database.py             # 数据库连接
│   │   ├── models/                 # 数据库模型
│   │   │   ├── __init__.py
│   │   │   ├── novel_project.py
│   │   │   ├── worldview.py
│   │   │   ├── scene.py
│   │   │   ├── character.py
│   │   │   ├── outline.py
│   │   │   ├── detailed_outline.py
│   │   │   ├── chapter.py
│   │   │   ├── ai_api_config.py
│   │   │   ├── ai_chat_template.py
│   │   │   ├── ai_chat_session.py
│   │   │   └── ai_chat_message.py
│   │   ├── schemas/                # Pydantic模型（请求/响应）
│   │   │   ├── __init__.py
│   │   │   ├── novel_project.py
│   │   │   ├── worldview.py
│   │   │   ├── scene.py
│   │   │   ├── character.py
│   │   │   ├── outline.py
│   │   │   ├── detailed_outline.py
│   │   │   ├── chapter.py
│   │   │   ├── ai_api_config.py
│   │   │   ├── ai_chat_template.py
│   │   │   ├── ai_chat_session.py
│   │   │   └── ai_chat_message.py
│   │   ├── routers/                # API路由
│   │   │   ├── __init__.py
│   │   │   ├── projects.py
│   │   │   ├── worldviews.py
│   │   │   ├── scenes.py
│   │   │   ├── characters.py
│   │   │   ├── outlines.py
│   │   │   ├── detailed_outlines.py
│   │   │   ├── chapters.py
│   │   │   └── ai.py
│   │   ├── services/               # 业务逻辑服务
│   │   │   ├── __init__.py
│   │   │   ├── project_service.py
│   │   │   ├── worldview_service.py
│   │   │   ├── scene_service.py
│   │   │   ├── character_service.py
│   │   │   ├── outline_service.py
│   │   │   ├── detailed_outline_service.py
│   │   │   ├── chapter_service.py
│   │   │   └── ai_service.py
│   │   ├── utils/                  # 工具函数
│   │   │   ├── __init__.py
│   │   │   ├── prompt_builder.py   # 提示词构建
│   │   │   └── response.py         # 响应封装
│   │   └── middleware/             # 中间件
│   │       ├── __init__.py
│   │       └── error_handler.py    # 错误处理
│   ├── tests/                      # 测试
│   │   ├── __init__.py
│   │   ├── conftest.py             # pytest配置
│   │   ├── test_projects.py
│   │   ├── test_worldviews.py
│   │   ├── test_scenes.py
│   │   ├── test_characters.py
│   │   ├── test_outlines.py
│   │   ├── test_detailed_outlines.py
│   │   ├── test_chapters.py
│   │   └── test_ai.py
│   ├── alembic/                    # 数据库迁移
│   │   ├── versions/
│   │   └── env.py
│   ├── requirements.txt            # 依赖包
│   └── .env                        # 环境变量
├── frontend/                   # 前端项目（预留）
├── .env.example                # 环境变量示例
└── README.md                   # 项目说明
```

### 数据库模型文件
- `backend/app/models/__init__.py` - 模型初始化
- `backend/app/models/novel_project.py` - 小说项目模型
- `backend/app/models/worldview.py` - 世界观模型
- `backend/app/models/scene.py` - 场景模型
- `backend/app/models/character.py` - 角色模型
- `backend/app/models/outline.py` - 大纲模型
- `backend/app/models/detailed_outline.py` - 细纲模型
- `backend/app/models/chapter.py` - 章节模型
- `backend/app/models/ai_api_config.py` - AI API配置模型
- `backend/app/models/ai_chat_template.py` - AI对话模板模型
- `backend/app/models/ai_chat_session.py` - AI对话会话模型
- `backend/app/models/ai_chat_message.py` - AI对话消息模型

### Pydantic模型文件
- `backend/app/schemas/__init__.py` - Schema初始化
- `backend/app/schemas/novel_project.py` - 小说项目请求/响应模型
- `backend/app/schemas/worldview.py` - 世界观请求/响应模型
- `backend/app/schemas/scene.py` - 场景请求/响应模型
- `backend/app/schemas/character.py` - 角色请求/响应模型
- `backend/app/schemas/outline.py` - 大纲请求/响应模型
- `backend/app/schemas/detailed_outline.py` - 细纲请求/响应模型
- `backend/app/schemas/chapter.py` - 章节请求/响应模型
- `backend/app/schemas/ai_api_config.py` - AI配置请求/响应模型
- `backend/app/schemas/ai_chat_template.py` - AI对话模板请求/响应模型
- `backend/app/schemas/ai_chat_session.py` - AI对话会话请求/响应模型
- `backend/app/schemas/ai_chat_message.py` - AI对话消息请求/响应模型

### API路由文件
- `backend/app/routers/__init__.py` - 路由初始化
- `backend/app/routers/projects.py` - 小说项目管理API
- `backend/app/routers/worldviews.py` - 世界观管理API
- `backend/app/routers/scenes.py` - 场景库管理API
- `backend/app/routers/characters.py` - 角色管理API
- `backend/app/routers/outlines.py` - 大纲管理API
- `backend/app/routers/detailed_outlines.py` - 细纲管理API
- `backend/app/routers/chapters.py` - 章节管理API
- `backend/app/routers/ai.py` - AI功能API（配置、对话、生成器）

### 服务层文件
- `backend/app/services/__init__.py` - 服务初始化
- `backend/app/services/project_service.py` - 小说项目服务
- `backend/app/services/worldview_service.py` - 世界观服务
- `backend/app/services/scene_service.py` - 场景服务
- `backend/app/services/character_service.py` - 角色服务
- `backend/app/services/outline_service.py` - 大纲服务
- `backend/app/services/detailed_outline_service.py` - 细纲服务
- `backend/app/services/chapter_service.py` - 章节服务
- `backend/app/services/ai_service.py` - AI服务基础类

### 工具函数文件
- `backend/app/utils/__init__.py` - 工具初始化
- `backend/app/utils/prompt_builder.py` - 提示词构建工具
- `backend/app/utils/response.py` - 响应封装工具

### 中间件文件
- `backend/app/middleware/__init__.py` - 中间件初始化
- `backend/app/middleware/error_handler.py` - 错误处理中间件

### 测试文件
- `backend/tests/__init__.py` - 测试初始化
- `backend/tests/conftest.py` - pytest配置和fixtures
- `backend/tests/test_projects.py` - 小说项目测试
- `backend/tests/test_worldviews.py` - 世界观测试
- `backend/tests/test_scenes.py` - 场景测试
- `backend/tests/test_characters.py` - 角色测试
- `backend/tests/test_outlines.py` - 大纲测试
- `backend/tests/test_detailed_outlines.py` - 细纲测试
- `backend/tests/test_chapters.py` - 章节测试
- `backend/tests/test_ai.py` - AI功能测试

### 配置文件
- `backend/app/__init__.py` - 应用初始化
- `backend/app/main.py` - FastAPI应用入口
- `backend/app/config.py` - 配置管理
- `backend/app/database.py` - 数据库连接
- `backend/requirements.txt` - Python依赖列表
- `backend/.env` - 环境变量（本地开发）
- `.env.example` - 环境变量示例
- `README.md` - 项目说明文档

### Notes
- 所有代码文件必须使用详细的中文注释
- 所有API接口必须有100%的单元测试覆盖
- 使用pytest运行测试：`cd backend && pytest tests/`
- 使用pytest运行特定测试：`cd backend && pytest tests/test_projects.py`
- 使用alembic进行数据库迁移：`cd backend && alembic upgrade head`

## Tasks

- [x] 1.0 项目初始化和基础架构搭建
  - [x] 1.1 创建项目目录结构（backend/app、backend/tests、backend/alembic等）
  - [x] 1.2 初始化Python虚拟环境和创建requirements.txt
  - [x] 1.3 配置FastAPI应用基础框架（backend/app/main.py）
  - [x] 1.4 配置数据库连接和SQLAlchemy ORM（backend/app/database.py）
  - [x] 1.5 配置Alembic数据库迁移工具
  - [x] 1.6 配置pytest测试框架和conftest.py
  - [x] 1.7 创建基础配置文件（backend/app/config.py、.env.example）
  - [x] 1.8 创建统一的API响应格式工具（backend/app/utils/response.py）
  - [x] 1.9 创建错误处理中间件（backend/app/middleware/error_handler.py）
  - [x] 1.10 创建提示词构建工具（backend/app/utils/prompt_builder.py）

- [x] 2.0 数据库模型和迁移脚本开发
  - [x] 2.1 创建小说项目表模型（backend/app/models/novel_project.py）
  - [x] 2.2 创建世界观表模型（backend/app/models/worldview.py）
  - [x] 2.3 创建场景库表模型（backend/app/models/scene.py）
  - [x] 2.4 创建角色表模型（backend/app/models/character.py）
  - [x] 2.5 创建大纲表模型（backend/app/models/outline.py）
  - [x] 2.6 创建细纲表模型（backend/app/models/detailed_outline.py）
  - [x] 2.7 创建章节表模型（backend/app/models/chapter.py）
  - [x] 2.8 创建AI API配置表模型（backend/app/models/ai_api_config.py）
  - [x] 2.9 创建AI对话模板表模型（backend/app/models/ai_chat_template.py）
  - [x] 2.10 创建AI对话会话表模型（backend/app/models/ai_chat_session.py）
  - [x] 2.11 创建AI对话消息表模型（backend/app/models/ai_chat_message.py）
  - [x] 2.12 编写所有模型的单元测试
  - [x] 2.13 生成并执行数据库迁移脚本

- [x] 3.0 小说项目管理模块开发
  - [x] 3.1 创建小说项目Pydantic模型（backend/app/schemas/novel_project.py）
  - [x] 3.2 创建小说项目服务（backend/app/services/project_service.py）
  - [x] 3.3 实现创建小说项目API（POST /api/v1/projects）
  - [x] 3.4 实现获取项目详情API（GET /api/v1/projects/{project_id}）
  - [x] 3.5 实现更新项目API（PUT /api/v1/projects/{project_id}）
  - [x] 3.6 实现查询项目列表API（GET /api/v1/projects）支持分页和排序
  - [x] 3.7 实现删除项目API（DELETE /api/v1/projects/{project_id}）软删除
  - [x] 3.8 编写小说项目管理模块的单元测试（100%覆盖）
  - [x] 3.9 在Swagger文档中添加小说项目API文档

- [x] 4.0 世界观管理模块开发
  - [x] 4.1 创建世界观Pydantic模型（backend/app/schemas/worldview.py）
  - [x] 4.2 创建世界观服务（backend/app/services/worldview_service.py）
  - [x] 4.3 实现创建世界观API（POST /api/v1/projects/{project_id}/worldviews）
  - [x] 4.4 实现获取世界观详情API（GET /api/v1/worldviews/{worldview_id}）
  - [x] 4.5 实现更新世界观API（PUT /api/v1/worldviews/{worldview_id}）支持版本管理
  - [x] 4.6 实现删除世界观API（DELETE /api/v1/worldviews/{worldview_id}）软删除
  - [x] 4.7 实现查询历史世界观列表API（GET /api/v1/projects/{project_id}/worldviews）
  - [x] 4.8 编写世界观管理模块的单元测试（100%覆盖）
  - [x] 4.9 在Swagger文档中添加世界观API文档

- [x] 5.0 场景库管理模块开发
  - [x] 5.1 创建场景Pydantic模型（backend/app/schemas/scene.py）
  - [x] 5.2 创建场景服务（backend/app/services/scene_service.py）
  - [x] 5.3 实现新建场景API（POST /api/v1/projects/{project_id}/scenes）
  - [x] 5.4 实现获取场景详情API（GET /api/v1/scenes/{scene_id}）
  - [x] 5.5 实现更新场景API（PUT /api/v1/scenes/{scene_id}）支持版本管理
  - [x] 5.6 实现删除场景API（DELETE /api/v1/scenes/{scene_id}）软删除
  - [x] 5.7 实现查询场景列表API（GET /api/v1/projects/{project_id}/scenes）支持按类型过滤
  - [x] 5.8 编写场景库管理模块的单元测试（100%覆盖）
  - [x] 5.9 在Swagger文档中添加场景API文档

- [x] 6.0 角色管理模块开发
  - [x] 6.1 创建角色Pydantic模型（backend/app/schemas/character.py）
  - [x] 6.2 创建角色服务（backend/app/services/character_service.py）
  - [x] 6.3 实现创建角色API（POST /api/v1/projects/{project_id}/characters）
  - [x] 6.4 实现获取角色详情API（GET /api/v1/characters/{character_id}）
  - [x] 6.5 实现更新角色API（PUT /api/v1/characters/{character_id}）支持版本管理
  - [x] 6.6 实现删除角色API（DELETE /api/v1/characters/{character_id}）软删除
  - [x] 6.7 实现查询角色列表API（GET /api/v1/projects/{project_id}/characters）
  - [x] 6.8 编写角色管理模块的单元测试（100%覆盖）
  - [x] 6.9 在Swagger文档中添加角色API文档

- [x] 7.0 大纲管理模块开发
  - [x] 7.1 创建大纲Pydantic模型（backend/app/schemas/outline.py）
  - [x] 7.2 创建大纲服务（backend/app/services/outline_service.py）
  - [x] 7.3 实现创建大纲API（POST /api/v1/projects/{project_id}/outlines）
  - [x] 7.4 实现获取大纲详情API（GET /api/v1/outlines/{outline_id}）
  - [x] 7.5 实现更新大纲API（PUT /api/v1/outlines/{outline_id}）支持激活状态切换
  - [x] 7.6 实现删除大纲API（DELETE /api/v1/outlines/{outline_id}）软删除
  - [x] 7.7 实现查询历史大纲记录API（GET /api/v1/projects/{project_id}/outlines）
  - [x] 7.8 编写大纲管理模块的单元测试（100%覆盖）
  - [x] 7.9 在Swagger文档中添加大纲API文档

- [x] 8.0 细纲管理模块开发
  - [x] 8.1 创建细纲Pydantic模型（backend/app/schemas/detailed_outline.py）
  - [x] 8.2 创建细纲服务（backend/app/services/detailed_outline_service.py）
  - [x] 8.3 实现创建细纲API（POST /api/v1/projects/{project_id}/detailed-outlines）
  - [x] 8.4 实现获取细纲详情API（GET /api/v1/detailed-outlines/{detailed_outline_id}）
  - [x] 8.5 实现更新细纲API（PUT /api/v1/detailed-outlines/{detailed_outline_id}）支持版本管理
  - [x] 8.6 实现获取细纲列表API（GET /api/v1/projects/{project_id}/detailed-outlines）
  - [x] 8.7 编写细纲管理模块的单元测试（100%覆盖）
  - [x] 8.8 在Swagger文档中添加细纲API文档

- [x] 9.0 章节管理模块开发
  - [x] 9.1 创建章节Pydantic模型（backend/app/schemas/chapter.py）
  - [x] 9.2 创建章节服务（backend/app/services/chapter_service.py）
  - [x] 9.3 实现创建章节API（POST /api/v1/projects/{project_id}/chapters）
  - [x] 9.4 实现获取章节详情API（GET /api/v1/chapters/{chapter_id}）
  - [x] 9.5 实现更新章节API（PUT /api/v1/chapters/{chapter_id}）支持版本管理
  - [x] 9.6 实现获取章节列表API（GET /api/v1/projects/{project_id}/chapters）
  - [x] 9.7 编写章节管理模块的单元测试（100%覆盖）
  - [x] 9.8 在Swagger文档中添加章节API文档

- [x] 10.0 AI配置管理模块开发
  - [x] 10.1 创建AI配置Pydantic模型（backend/app/schemas/ai_api_config.py）
  - [x] 10.2 实现创建AI API配置API（POST /api/v1/ai/api-configs）
  - [x] 10.3 实现获取AI配置列表API（GET /api/v1/ai/api-configs）
  - [x] 10.4 实现更新AI配置API（PUT /api/v1/ai/api-configs/{config_id}）
  - [x] 10.5 实现删除AI配置API（DELETE /api/v1/ai/api-configs/{config_id}）软删除
  - [x] 10.6 实现获取模型列表API（GET /api/v1/ai/api-configs/{config_id}/models）调用AI服务商API
  - [x] 10.7 编写AI配置管理模块的单元测试（100%覆盖）
  - [x] 10.8 在Swagger文档中添加AI配置API文档

- [x] 11.0 AI对话管理模块开发
  - [x] 11.1 创建AI对话模板Pydantic模型（backend/app/schemas/ai_chat_template.py）
  - [x] 11.2 实现创建对话模板API（POST /api/v1/ai/chat-templates）
  - [x] 11.3 实现获取对话模板列表API（GET /api/v1/ai/chat-templates）
  - [x] 11.4 创建AI对话会话Pydantic模型（backend/app/schemas/ai_chat_session.py）
  - [x] 11.5 创建AI对话消息Pydantic模型（backend/app/schemas/ai_chat_message.py）
  - [x] 11.6 实现创建对话会话API（POST /api/v1/ai/chat-sessions）
  - [x] 11.7 实现发送消息API（POST /api/v1/ai/chat-sessions/{session_id}/messages）支持多轮对话
  - [x] 11.8 实现获取对话历史API（GET /api/v1/ai/chat-sessions/{session_id}/messages）
  - [x] 11.9 编写AI对话管理模块的单元测试（100%覆盖）
  - [x] 11.10 在Swagger文档中添加AI对话API文档

- [x] 12.0 AI生成器功能模块开发
  - [x] 12.1 创建AI服务基础类（backend/app/services/ai_service.py）
  - [x] 12.2 实现灵感生成器API（POST /api/v1/ai/inspiration-generator）
  - [x] 12.3 实现世界观生成器API（POST /api/v1/ai/worldview-generator）
  - [x] 12.4 实现角色生成器API（POST /api/v1/ai/character-generator）
  - [x] 12.5 实现大纲生成器API（POST /api/v1/ai/outline-generator）
  - [x] 12.6 实现细纲生成器API（POST /api/v1/ai/detailed-outline-generator）
  - [x] 12.7 实现章节生成器API（POST /api/v1/ai/chapter-generator）
  - [x] 12.8 编写AI生成器功能模块的单元测试（100%覆盖）
  - [x] 12.9 在Swagger文档中添加AI生成器API文档

- [x] 13.0 数据导出功能开发
  - [x] 13.1 实现导出小说为纯文本API（GET /api/v1/projects/{project_id}/export）
  - [x] 13.2 编写数据导出功能的单元测试（100%覆盖）
  - [x] 13.3 在Swagger文档中添加数据导出API文档

- [x] 14.0 集成测试和文档完善
  - [x] 14.1 编写集成测试用例（测试完整业务流程）
  - [x] 14.2 配置Swagger UI API文档（确保所有接口都有完整文档）
  - [x] 14.3 编写README文档（项目说明、安装步骤、运行方法）
  - [x] 14.4 编写API使用示例文档（包含curl示例和Python示例）
  - [x] 14.5 编写部署文档（Docker部署、环境配置等）
  - [x] 14.6 运行完整测试套件确保所有测试通过
  - [x] 14.7 代码质量检查（pep8、类型检查等）

---

## 开发原则

1. **语言要求**：所有对话输出使用中文，所有文档使用中文输出
2. **代码注释**：代码需要有非常详细的中文注释
3. **测试覆盖**：代码开发完成之后需要完整的测试，后端需要覆盖到每个接口
4. **Git管理**：项目代码使用Git管理，代码开发完成之后，需取得用户同意后提交，附带详细的提交message
5. **数据库约束**：所有数据库操作不允许使用外键，需在应用代码层面进行控制
6. **开发方式**：使用同步方式开发，不使用异步编程
7. **技术栈**：Python 3.11+ + FastAPI + PostgreSQL + SQLAlchemy 2.0+ + pytest + Alembic

---

## 文档版本

- **版本**: 1.0
- **创建日期**: 2026-01-17
- **基于文档**: 0002-tech-implementation-plan.md