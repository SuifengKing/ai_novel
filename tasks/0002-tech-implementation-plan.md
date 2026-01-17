# AI小说创作工具后端 - 技术方案实现文档

## 1. 文档概述

### 1.1 文档目的
本文档详细描述AI小说创作工具后端的技术实现方案，包括数据库设计、API接口定义、服务端处理流程等内容，为开发实施提供详细的技术指导。

### 1.2 技术栈
- **后端框架**: Python 3.11+ + FastAPI
- **数据库**: PostgreSQL 14+
- **ORM**: SQLAlchemy 2.0+
- **API文档**: Swagger UI (FastAPI内置)
- **测试框架**: pytest
- **数据库迁移**: Alembic
- **AI集成**: OpenAI Python SDK

### 1.3 开发原则
- 使用同步方式开发，不使用异步编程
- 所有代码使用中文注释
- 所有接口100%测试覆盖
- 遵循RESTful API设计规范

---

## 2. 数据库设计

### 2.1 数据库表结构

#### 2.1.1 小说项目表 (novel_projects)

```sql
CREATE TABLE novel_projects (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL COMMENT '项目名称',
    theme TEXT COMMENT '主题设定',
    genre VARCHAR(100) COMMENT '小说类型',
    description TEXT COMMENT '项目描述',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间',
    deleted_at TIMESTAMP COMMENT '删除时间（软删除）'
);

-- 索引
CREATE INDEX idx_novel_projects_deleted_at ON novel_projects(deleted_at);
CREATE INDEX idx_novel_projects_created_at ON novel_projects(created_at);
CREATE INDEX idx_novel_projects_updated_at ON novel_projects(updated_at);
```

**字段说明**:
- `id`: 主键，自增
- `name`: 项目名称，必填
- `theme`: 主题设定，文本类型
- `genre`: 小说类型（如玄幻、都市、科幻等）
- `description`: 项目描述
- `created_at`: 创建时间
- `updated_at`: 更新时间
- `deleted_at`: 删除时间，用于软删除

---

#### 2.1.2 世界观表 (worldviews)

```sql
CREATE TABLE worldviews (
    id SERIAL PRIMARY KEY,
    project_id INTEGER NOT NULL COMMENT '关联的小说项目ID',
    version INTEGER NOT NULL DEFAULT 1 COMMENT '版本号',
    era_background TEXT COMMENT '时代背景',
    geography TEXT COMMENT '地理环境',
    social_structure TEXT COMMENT '社会结构',
    culture_customs TEXT COMMENT '文化风俗',
    internal_rules TEXT COMMENT '内部逻辑规则（修炼体系、魔法系统、科技水平等）',
    is_active BOOLEAN NOT NULL DEFAULT FALSE COMMENT '是否为当前激活的世界观',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间',
    deleted_at TIMESTAMP COMMENT '删除时间（软删除）'
);

-- 索引
CREATE INDEX idx_worldviews_project_id ON worldviews(project_id);
CREATE INDEX idx_worldviews_is_active ON worldviews(is_active);
CREATE INDEX idx_worldviews_deleted_at ON worldviews(deleted_at);
CREATE INDEX idx_worldviews_created_at ON worldviews(created_at);
```

**字段说明**:
- `id`: 主键，自增
- `project_id`: 关联的小说项目ID
- `version`: 版本号，每次更新时递增
- `era_background`: 时代背景
- `geography`: 地理环境
- `social_structure`: 社会结构
- `culture_customs`: 文化风俗
- `internal_rules`: 内部逻辑规则
- `is_active`: 是否激活，同一项目只能有一个激活的世界观
- `created_at`: 创建时间
- `updated_at`: 更新时间
- `deleted_at`: 删除时间

**版本管理说明**: 更新世界观时，将旧版本标记为删除，创建新版本，version递增，并更新关联记录

---

#### 2.1.3 场景库表 (scenes)

```sql
CREATE TABLE scenes (
    id SERIAL PRIMARY KEY,
    project_id INTEGER NOT NULL COMMENT '关联的小说项目ID',
    version INTEGER NOT NULL DEFAULT 1 COMMENT '版本号',
    name VARCHAR(255) NOT NULL COMMENT '场景名称',
    description TEXT COMMENT '场景描述',
    scene_type VARCHAR(100) COMMENT '场景类型（城市、宗门、战场、秘境等）',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间',
    deleted_at TIMESTAMP COMMENT '删除时间（软删除）'
);

-- 索引
CREATE INDEX idx_scenes_project_id ON scenes(project_id);
CREATE INDEX idx_scenes_scene_type ON scenes(scene_type);
CREATE INDEX idx_scenes_deleted_at ON scenes(deleted_at);
CREATE INDEX idx_scenes_created_at ON scenes(created_at);
```

**字段说明**:
- `id`: 主键，自增
- `project_id`: 关联的小说项目ID
- `version`: 版本号，每次更新时递增
- `name`: 场景名称，必填
- `description`: 场景描述
- `scene_type`: 场景类型
- `created_at`: 创建时间
- `updated_at`: 更新时间
- `deleted_at`: 删除时间

**版本管理说明**: 更新场景时，将旧版本标记为删除，创建新版本，version递增，并更新关联记录

---

#### 2.1.4 角色表 (characters)

```sql
CREATE TABLE characters (
    id SERIAL PRIMARY KEY,
    project_id INTEGER NOT NULL COMMENT '关联的小说项目ID',
    version INTEGER NOT NULL DEFAULT 1 COMMENT '版本号',
    name VARCHAR(255) NOT NULL COMMENT '角色姓名',
    age INTEGER COMMENT '年龄',
    appearance TEXT COMMENT '外貌描述',
    personality TEXT COMMENT '性格特征',
    background_story TEXT COMMENT '故事背景',
    abilities TEXT COMMENT '能力描述',
    growth_arc TEXT COMMENT '成长弧线',
    relationships TEXT COMMENT '人物关系网络（JSON格式）',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间',
    deleted_at TIMESTAMP COMMENT '删除时间（软删除）'
);

-- 索引
CREATE INDEX idx_characters_project_id ON characters(project_id);
CREATE INDEX idx_characters_deleted_at ON characters(deleted_at);
CREATE INDEX idx_characters_created_at ON characters(created_at);
```

**字段说明**:
- `id`: 主键，自增
- `project_id`: 关联的小说项目ID
- `version`: 版本号，每次更新时递增
- `name`: 角色姓名，必填
- `age`: 年龄
- `appearance`: 外貌描述
- `personality`: 性格特征
- `background_story`: 故事背景
- `abilities`: 能力描述
- `growth_arc`: 成长弧线
- `relationships`: 人物关系网络（JSON格式存储）
- `created_at`: 创建时间
- `updated_at`: 更新时间
- `deleted_at`: 删除时间

**版本管理说明**: 更新角色时，将旧版本标记为删除，创建新版本，version递增，并更新关联记录

---

#### 2.1.5 大纲表 (outlines)

```sql
CREATE TABLE outlines (
    id SERIAL PRIMARY KEY,
    project_id INTEGER NOT NULL COMMENT '关联的小说项目ID',
    content TEXT NOT NULL COMMENT '大纲内容',
    structure JSONB COMMENT '大纲结构（JSON格式）',
    is_active BOOLEAN NOT NULL DEFAULT FALSE COMMENT '是否为当前激活的大纲',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间',
    deleted_at TIMESTAMP COMMENT '删除时间（软删除）'
);

-- 索引
CREATE INDEX idx_outlines_project_id ON outlines(project_id);
CREATE INDEX idx_outlines_is_active ON outlines(is_active);
CREATE INDEX idx_outlines_deleted_at ON outlines(deleted_at);
CREATE INDEX idx_outlines_created_at ON outlines(created_at);
```

**字段说明**:
- `id`: 主键，自增
- `project_id`: 关联的小说项目ID
- `content`: 大纲内容，必填
- `structure`: 大纲结构（JSONB格式，存储结构化数据）
- `is_active`: 是否激活，同一项目只能有一个激活的大纲
- `created_at`: 创建时间
- `updated_at`: 更新时间
- `deleted_at`: 删除时间

**大纲说明**: 大纲是故事的整体结构和主要情节规划，描述故事的开端、发展、高潮、结局等核心情节，但不精确到每一章的具体内容。细纲才是精确到每一章的详细安排。

---

#### 2.1.6 细纲表 (detailed_outlines)

```sql
CREATE TABLE detailed_outlines (
    id SERIAL PRIMARY KEY,
    project_id INTEGER NOT NULL COMMENT '关联的小说项目ID',
    outline_id INTEGER COMMENT '关联的大纲ID（可选）',
    version INTEGER NOT NULL DEFAULT 1 COMMENT '版本号',
    chapter_number INTEGER NOT NULL COMMENT '章节序号',
    content TEXT NOT NULL COMMENT '细纲内容',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间',
    deleted_at TIMESTAMP COMMENT '删除时间（软删除）'
);

-- 索引
CREATE INDEX idx_detailed_outlines_project_id ON detailed_outlines(project_id);
CREATE INDEX idx_detailed_outlines_outline_id ON detailed_outlines(outline_id);
CREATE INDEX idx_detailed_outlines_chapter_number ON detailed_outlines(chapter_number);
CREATE INDEX idx_detailed_outlines_deleted_at ON detailed_outlines(deleted_at);
```

**字段说明**:
- `id`: 主键，自增
- `project_id`: 关联的小说项目ID
- `outline_id`: 关联的大纲ID（可为空）
- `version`: 版本号，每次更新时递增
- `chapter_number`: 章节序号，必填
- `content`: 细纲内容，必填
- `created_at`: 创建时间
- `updated_at`: 更新时间
- `deleted_at`: 删除时间

**版本管理说明**: 更新细纲时，将旧版本标记为删除，创建新版本，version递增，并更新关联记录

---

#### 2.1.7 章节表 (chapters)

```sql
CREATE TABLE chapters (
    id SERIAL PRIMARY KEY,
    project_id INTEGER NOT NULL COMMENT '关联的小说项目ID',
    outline_id INTEGER COMMENT '关联的大纲ID（可选）',
    detailed_outline_id INTEGER COMMENT '关联的细纲ID（可选）',
    version INTEGER NOT NULL DEFAULT 1 COMMENT '版本号',
    chapter_number INTEGER NOT NULL COMMENT '章节序号',
    title VARCHAR(255) NOT NULL COMMENT '章节标题',
    content TEXT COMMENT '章节内容',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间',
    deleted_at TIMESTAMP COMMENT '删除时间（软删除）'
);

-- 索引
CREATE INDEX idx_chapters_project_id ON chapters(project_id);
CREATE INDEX idx_chapters_outline_id ON chapters(outline_id);
CREATE INDEX idx_chapters_detailed_outline_id ON chapters(detailed_outline_id);
CREATE INDEX idx_chapters_chapter_number ON chapters(chapter_number);
CREATE INDEX idx_chapters_deleted_at ON chapters(deleted_at);
```

**字段说明**:
- `id`: 主键，自增
- `project_id`: 关联的小说项目ID
- `outline_id`: 关联的大纲ID（可为空）
- `detailed_outline_id`: 关联的细纲ID（可为空）
- `version`: 版本号，每次更新时递增
- `chapter_number`: 章节序号，必填
- `title`: 章节标题，必填
- `content`: 章节内容
- `created_at`: 创建时间
- `updated_at`: 更新时间
- `deleted_at`: 删除时间

**版本管理说明**: 更新章节时，将旧版本标记为删除，创建新版本，version递增，并更新关联记录

---

#### 2.1.8 AI API配置表 (ai_api_configs)

```sql
CREATE TABLE ai_api_configs (
    id SERIAL PRIMARY KEY,
    provider_name VARCHAR(100) NOT NULL COMMENT '服务商名称（如openai、claude等）',
    api_url VARCHAR(500) NOT NULL COMMENT 'API URL',
    api_key VARCHAR(500) NOT NULL COMMENT 'API Key',
    is_enabled BOOLEAN NOT NULL DEFAULT TRUE COMMENT '是否启用',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间',
    deleted_at TIMESTAMP COMMENT '删除时间（软删除）'
);

-- 索引
CREATE INDEX idx_ai_api_configs_provider_name ON ai_api_configs(provider_name);
CREATE INDEX idx_ai_api_configs_is_enabled ON ai_api_configs(is_enabled);
CREATE INDEX idx_ai_api_configs_deleted_at ON ai_api_configs(deleted_at);
```

**字段说明**:
- `id`: 主键，自增
- `provider_name`: 服务商名称，必填
- `api_url`: API URL，必填
- `api_key`: API Key，必填
- `is_enabled`: 是否启用
- `created_at`: 创建时间
- `updated_at`: 更新时间
- `deleted_at`: 删除时间

**注意**: 模型列表通过调用AI服务商的API动态获取，不在配置中存储

---

#### 2.1.9 AI对话模板表 (ai_chat_templates)

```sql
CREATE TABLE ai_chat_templates (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL COMMENT '模板名称',
    role_setting TEXT COMMENT '角色设定',
    system_prompt TEXT COMMENT '系统提示词',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间',
    deleted_at TIMESTAMP COMMENT '删除时间（软删除）'
);

-- 索引
CREATE INDEX idx_ai_chat_templates_name ON ai_chat_templates(name);
CREATE INDEX idx_ai_chat_templates_deleted_at ON ai_chat_templates(deleted_at);
```

**字段说明**:
- `id`: 主键，自增
- `name`: 模板名称，必填（如作家、编辑、审稿人）
- `role_setting`: 角色设定
- `system_prompt`: 系统提示词
- `created_at`: 创建时间
- `updated_at`: 更新时间
- `deleted_at`: 删除时间

---

#### 2.1.10 AI对话会话表 (ai_chat_sessions)

```sql
CREATE TABLE ai_chat_sessions (
    id SERIAL PRIMARY KEY,
    template_id INTEGER COMMENT '使用的模板ID（可选）',
    api_config_id INTEGER NOT NULL COMMENT '使用的API配置ID',
    session_name VARCHAR(255) COMMENT '会话名称',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '更新时间',
    deleted_at TIMESTAMP COMMENT '删除时间（软删除）'
);

-- 索引
CREATE INDEX idx_ai_chat_sessions_template_id ON ai_chat_sessions(template_id);
CREATE INDEX idx_ai_chat_sessions_api_config_id ON ai_chat_sessions(api_config_id);
CREATE INDEX idx_ai_chat_sessions_deleted_at ON ai_chat_sessions(deleted_at);
CREATE INDEX idx_ai_chat_sessions_created_at ON ai_chat_sessions(created_at);
```

**字段说明**:
- `id`: 主键，自增
- `template_id`: 使用的模板ID（可为空）
- `api_config_id`: 使用的API配置ID，必填
- `session_name`: 会话名称
- `created_at`: 创建时间
- `updated_at`: 更新时间
- `deleted_at`: 删除时间

**注意**: 模型选择通过参数动态传递，不存储在表中

---

#### 2.1.11 AI对话消息表 (ai_chat_messages)

```sql
CREATE TABLE ai_chat_messages (
    id SERIAL PRIMARY KEY,
    session_id INTEGER NOT NULL COMMENT '会话ID',
    role VARCHAR(50) NOT NULL COMMENT '角色（user、assistant、system）',
    content TEXT NOT NULL COMMENT '消息内容',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间'
);

-- 索引
CREATE INDEX idx_ai_chat_messages_session_id ON ai_chat_messages(session_id);
CREATE INDEX idx_ai_chat_messages_created_at ON ai_chat_messages(created_at);
```

**字段说明**:
- `id`: 主键，自增
- `session_id`: 会话ID，必填
- `role`: 角色（user、assistant、system），必填
- `content`: 消息内容，必填
- `created_at`: 创建时间

---

### 2.2 数据库关系图

```
novel_projects (小说项目)
    ├── worldviews (世界观) [1:N]
    ├── scenes (场景) [1:N]
    ├── characters (角色) [1:N]
    ├── outlines (大纲) [1:N，通过is_active标记激活]
    ├── detailed_outlines (细纲) [1:N]
    │       └── chapters (章节) [1:N]
    └── chapters (章节) [1:N]

ai_api_configs (AI配置)
    └── ai_chat_sessions (对话会话) [1:N]
            ├── ai_chat_templates (对话模板) [N:1]
            └── ai_chat_messages (对话消息) [1:N]
```

**注意**: 本项目不使用外键约束，表之间通过ID字段关联

---

## 3. API接口定义

### 3.1 通用说明

#### 3.1.1 响应格式
所有接口统一使用以下响应格式：

**成功响应**:
```json
{
    "code": 200,
    "message": "success",
    "data": {}
}
```

**失败响应**:
```json
{
    "code": 400,
    "message": "错误描述",
    "data": null
}
```

#### 3.1.2 分页参数
```
page: 页码，从1开始
page_size: 每页数量，默认20，最大100
```

#### 3.1.3 排序参数
```
sort_by: 排序字段（如created_at、updated_at）
sort_order: 排序方向（asc、desc）
```

#### 3.1.4 HTTP状态码
- 200: 成功
- 201: 创建成功
- 400: 请求参数错误
- 404: 资源不存在
- 500: 服务器内部错误

---

### 3.2 小说项目管理模块

#### 3.2.1 创建小说项目
**接口路径**: `POST /api/v1/projects`

**请求参数**:
```json
{
    "name": "我的第一部小说",
    "theme": "修仙世界",
    "genre": "玄幻",
    "description": "一个关于修仙的故事"
}
```

**响应示例**:
```json
{
    "code": 201,
    "message": "创建成功",
    "data": {
        "id": 1,
        "name": "我的第一部小说",
        "theme": "修仙世界",
        "genre": "玄幻",
        "description": "一个关于修仙的故事",
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证请求参数（name必填）
2. 创建NovelProject对象
3. 保存到数据库
4. 返回创建的项目信息

---

#### 3.2.2 获取项目详情
**接口路径**: `GET /api/v1/projects/{project_id}`

**路径参数**:
- `project_id`: 项目ID

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "name": "我的第一部小说",
        "theme": "修仙世界",
        "genre": "玄幻",
        "description": "一个关于修仙的故事",
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 从数据库查询项目信息
3. 返回项目详情
4. 如果不存在，返回404

---

#### 3.2.3 更新项目
**接口路径**: `PUT /api/v1/projects/{project_id}`

**路径参数**:
- `project_id`: 项目ID

**请求参数**:
```json
{
    "name": "我的第一部小说（更新）",
    "theme": "修仙世界",
    "genre": "玄幻",
    "description": "一个关于修仙的故事，更加详细"
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "更新成功",
    "data": {
        "id": 1,
        "name": "我的第一部小说（更新）",
        "theme": "修仙世界",
        "genre": "玄幻",
        "description": "一个关于修仙的故事，更加详细",
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:05:00Z"
    }
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 验证请求参数
3. 更新项目信息（自动更新updated_at）
4. 保存到数据库
5. 返回更新后的项目信息

---

#### 3.2.4 查询小说项目列表
**接口路径**: `GET /api/v1/projects`

**查询参数**:
```
page: 1
page_size: 20
sort_by: created_at
sort_order: desc
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "items": [
            {
                "id": 1,
                "name": "我的第一部小说",
                "theme": "修仙世界",
                "genre": "玄幻",
                "description": "一个关于修仙的故事",
                "created_at": "2026-01-17T10:00:00Z",
                "updated_at": "2026-01-17T10:00:00Z"
            }
        ],
        "total": 1,
        "page": 1,
        "page_size": 20,
        "total_pages": 1
    }
}
```

**服务端处理流程**:
1. 解析查询参数
2. 从数据库查询项目列表（排除已删除的）
3. 应用排序和分页
4. 返回分页结果

---

#### 3.2.5 删除小说项目
**接口路径**: `DELETE /api/v1/projects/{project_id}`

**路径参数**:
- `project_id`: 项目ID

**响应示例**:
```json
{
    "code": 200,
    "message": "删除成功",
    "data": null
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 执行软删除（设置deleted_at）
3. 保存到数据库
4. 返回成功

---

### 3.3 世界观管理模块

#### 3.3.1 创建世界观
**接口路径**: `POST /api/v1/projects/{project_id}/worldviews`

**路径参数**:
- `project_id`: 项目ID

**请求参数**:
```json
{
    "era_background": "古代修仙时代",
    "geography": "九州大陆，分为东、南、西、北、中五大区域",
    "social_structure": "宗门、家族、散修三级体系",
    "culture_customs": "崇尚实力，弱肉强食",
    "internal_rules": "炼气、筑基、金丹、元婴、化神五大境界",
    "is_active": true
}
```

**响应示例**:
```json
{
    "code": 201,
    "message": "创建成功",
    "data": {
        "id": 1,
        "project_id": 1,
        "version": 1,
        "era_background": "古代修仙时代",
        "geography": "九州大陆，分为东、南、西、北、中五大区域",
        "social_structure": "宗门、家族、散修三级体系",
        "culture_customs": "崇尚实力，弱肉强食",
        "internal_rules": "炼气、筑基、金丹、元婴、化神五大境界",
        "is_active": true,
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 如果is_active为true，将该项目的其他世界观设置为false
3. 创建Worldview对象
4. 保存到数据库
5. 返回创建的世界观信息

---

#### 3.3.2 获取世界观详情
**接口路径**: `GET /api/v1/worldviews/{worldview_id}`

**路径参数**:
- `worldview_id`: 世界观ID

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "project_id": 1,
        "version": 1,
        "era_background": "古代修仙时代",
        "geography": "九州大陆，分为东、南、西、北、中五大区域",
        "social_structure": "宗门、家族、散修三级体系",
        "culture_customs": "崇尚实力，弱肉强食",
        "internal_rules": "炼气、筑基、金丹、元婴、化神五大境界",
        "is_active": true,
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证worldview_id是否存在
2. 从数据库查询世界观信息
3. 返回世界观详情
4. 如果不存在，返回404

---

#### 3.3.3 更新世界观
**接口路径**: `PUT /api/v1/worldviews/{worldview_id}`

**路径参数**:
- `worldview_id`: 世界观ID

**请求参数**:
```json
{
    "era_background": "古代修仙时代（更新）",
    "geography": "九州大陆，分为东、南、西、北、中五大区域",
    "social_structure": "宗门、家族、散修三级体系",
    "culture_customs": "崇尚实力，弱肉强食",
    "internal_rules": "炼气、筑基、金丹、元婴、化神五大境界",
    "is_active": false
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "更新成功",
    "data": {
        "id": 2,
        "project_id": 1,
        "version": 2,
        "era_background": "古代修仙时代（更新）",
        "geography": "九州大陆，分为东、南、西、北、中五大区域",
        "social_structure": "宗门、家族、散修三级体系",
        "culture_customs": "崇尚实力，弱肉强食",
        "internal_rules": "炼气、筑基、金丹、元婴、化神五大境界",
        "is_active": false,
        "created_at": "2026-01-17T10:05:00Z",
        "updated_at": "2026-01-17T10:05:00Z"
    }
}
```

**服务端处理流程**:
1. 验证worldview_id是否存在
2. 验证请求参数
3. 将旧版本标记为删除（设置deleted_at）
4. 创建新版本，version递增
5. 如果is_active从false变为true，将该项目的其他世界观设置为false
6. 保存新版本到数据库
7. 更新关联记录（如果有其他表引用了旧版本，更新为新版本ID）
8. 返回新版本的世界观信息

---

#### 3.3.4 删除世界观
**接口路径**: `DELETE /api/v1/worldviews/{worldview_id}`

**路径参数**:
- `worldview_id`: 世界观ID

**响应示例**:
```json
{
    "code": 200,
    "message": "删除成功",
    "data": null
}
```

**服务端处理流程**:
1. 验证worldview_id是否存在
2. 执行软删除（设置deleted_at）
3. 保存到数据库
4. 返回成功

---

#### 3.3.5 查询历史世界观列表
**接口路径**: `GET /api/v1/projects/{project_id}/worldviews`

**路径参数**:
- `project_id`: 项目ID

**查询参数**:
```
page: 1
page_size: 20
sort_by: created_at
sort_order: desc
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "items": [
            {
                "id": 1,
                "project_id": 1,
                "version": 1,
                "era_background": "古代修仙时代",
                "geography": "九州大陆，分为东、南、西、北、中五大区域",
                "social_structure": "宗门、家族、散修三级体系",
                "culture_customs": "崇尚实力，弱肉强食",
                "internal_rules": "炼气、筑基、金丹、元婴、化神五大境界",
                "is_active": true,
                "created_at": "2026-01-17T10:00:00Z",
                "updated_at": "2026-01-17T10:00:00Z"
            }
        ],
        "total": 1,
        "page": 1,
        "page_size": 20,
        "total_pages": 1
    }
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 解析查询参数
3. 从数据库查询该项目的世界观列表（排除已删除的）
4. 应用排序和分页
5. 返回分页结果

---

### 3.4 场景库管理模块

#### 3.4.1 新建场景
**接口路径**: `POST /api/v1/projects/{project_id}/scenes`

**路径参数**:
- `project_id`: 项目ID

**请求参数**:
```json
{
    "name": "青云宗",
    "description": "位于东域的顶级修仙宗门，以剑道闻名",
    "scene_type": "宗门"
}
```

**响应示例**:
```json
{
    "code": 201,
    "message": "创建成功",
    "data": {
        "id": 1,
        "project_id": 1,
        "version": 1,
        "name": "青云宗",
        "description": "位于东域的顶级修仙宗门，以剑道闻名",
        "scene_type": "宗门",
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 验证请求参数（name必填）
3. 创建Scene对象
4. 保存到数据库
5. 返回创建的场景信息

---

#### 3.4.2 获取场景详情
**接口路径**: `GET /api/v1/scenes/{scene_id}`

**路径参数**:
- `scene_id`: 场景ID

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "project_id": 1,
        "version": 1,
        "name": "青云宗",
        "description": "位于东域的顶级修仙宗门，以剑道闻名",
        "scene_type": "宗门",
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证scene_id是否存在
2. 从数据库查询场景信息
3. 返回场景详情
4. 如果不存在，返回404

---

#### 3.4.3 更新场景
**接口路径**: `PUT /api/v1/scenes/{scene_id}`

**路径参数**:
- `scene_id`: 场景ID

**请求参数**:
```json
{
    "name": "青云宗（更新）",
    "description": "位于东域的顶级修仙宗门，以剑道闻名，传承万年",
    "scene_type": "宗门"
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "更新成功",
    "data": {
        "id": 2,
        "project_id": 1,
        "version": 2,
        "name": "青云宗（更新）",
        "description": "位于东域的顶级修仙宗门，以剑道闻名，传承万年",
        "scene_type": "宗门",
        "created_at": "2026-01-17T10:05:00Z",
        "updated_at": "2026-01-17T10:05:00Z"
    }
}
```

**服务端处理流程**:
1. 验证scene_id是否存在
2. 验证请求参数
3. 将旧版本标记为删除（设置deleted_at）
4. 创建新版本，version递增
5. 保存新版本到数据库
6. 更新关联记录（如果有其他表引用了旧版本，更新为新版本ID）
7. 返回新版本的场景信息

---

#### 3.4.4 删除场景
**接口路径**: `DELETE /api/v1/scenes/{scene_id}`

**路径参数**:
- `scene_id`: 场景ID

**响应示例**:
```json
{
    "code": 200,
    "message": "删除成功",
    "data": null
}
```

**服务端处理流程**:
1. 验证scene_id是否存在
2. 执行软删除（设置deleted_at）
3. 保存到数据库
4. 返回成功

---

#### 3.4.5 查询所有场景详情列表
**接口路径**: `GET /api/v1/projects/{project_id}/scenes`

**路径参数**:
- `project_id`: 项目ID

**查询参数**:
```
page: 1
page_size: 20
sort_by: created_at
sort_order: desc
scene_type: 宗门（可选，按场景类型过滤）
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "items": [
            {
                "id": 1,
                "project_id": 1,
                "version": 1,
                "name": "青云宗",
                "description": "位于东域的顶级修仙宗门，以剑道闻名",
                "scene_type": "宗门",
                "created_at": "2026-01-17T10:00:00Z",
                "updated_at": "2026-01-17T10:00:00Z"
            }
        ],
        "total": 1,
        "page": 1,
        "page_size": 20,
        "total_pages": 1
    }
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 解析查询参数
3. 从数据库查询该项目的场景列表（排除已删除的）
4. 应用过滤、排序和分页
5. 返回分页结果

---

### 3.5 角色管理模块

#### 3.5.1 创建角色
**接口路径**: `POST /api/v1/projects/{project_id}/characters`

**路径参数**:
- `project_id`: 项目ID

**请求参数**:
```json
{
    "name": "林凡",
    "age": 18,
    "appearance": "身材修长，面容清秀，眼神坚毅",
    "personality": "坚韧不拔，重情重义，富有正义感",
    "background_story": "出生于偏远山村，父母早亡，独自一人闯荡修仙界",
    "abilities": "修炼天赋极高，领悟力强",
    "growth_arc": "从山村少年成长为一代宗师",
    "relationships": {"friends": ["张三", "李四"], "enemies": ["王五"]}
}
```

**响应示例**:
```json
{
    "code": 201,
    "message": "创建成功",
    "data": {
        "id": 1,
        "project_id": 1,
        "version": 1,
        "name": "林凡",
        "age": 18,
        "appearance": "身材修长，面容清秀，眼神坚毅",
        "personality": "坚韧不拔，重情重义，富有正义感",
        "background_story": "出生于偏远山村，父母早亡，独自一人闯荡修仙界",
        "abilities": "修炼天赋极高，领悟力强",
        "growth_arc": "从山村少年成长为一代宗师",
        "relationships": {"friends": ["张三", "李四"], "enemies": ["王五"]},
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 验证请求参数（name必填）
3. 将relationships转换为JSON字符串
4. 创建Character对象
5. 保存到数据库
6. 返回创建的角色信息

---

#### 3.5.2 获取角色详情
**接口路径**: `GET /api/v1/characters/{character_id}`

**路径参数**:
- `character_id`: 角色ID

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "project_id": 1,
        "version": 1,
        "name": "林凡",
        "age": 18,
        "appearance": "身材修长，面容清秀，眼神坚毅",
        "personality": "坚韧不拔，重情重义，富有正义感",
        "background_story": "出生于偏远山村，父母早亡，独自一人闯荡修仙界",
        "abilities": "修炼天赋极高，领悟力强",
        "growth_arc": "从山村少年成长为一代宗师",
        "relationships": {"friends": ["张三", "李四"], "enemies": ["王五"]},
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证character_id是否存在
2. 从数据库查询角色信息
3. 将relationships从JSON字符串解析为对象
4. 返回角色详情
5. 如果不存在，返回404

---

#### 3.5.3 更新角色
**接口路径**: `PUT /api/v1/characters/{character_id}`

**路径参数**:
- `character_id`: 角色ID

**请求参数**:
```json
{
    "name": "林凡（更新）",
    "age": 19,
    "appearance": "身材修长，面容清秀，眼神坚毅，气质更加沉稳",
    "personality": "坚韧不拔，重情重义，富有正义感",
    "background_story": "出生于偏远山村，父母早亡，独自一人闯荡修仙界",
    "abilities": "修炼天赋极高，领悟力强，剑道天赋出众",
    "growth_arc": "从山村少年成长为一代宗师",
    "relationships": {"friends": ["张三", "李四", "赵六"], "enemies": ["王五"]}
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "更新成功",
    "data": {
        "id": 1,
        "project_id": 1,
        "name": "林凡（更新）",
        "age": 19,
        "appearance": "身材修长，面容清秀，眼神坚毅，气质更加沉稳",
        "personality": "坚韧不拔，重情重义，富有正义感",
        "background_story": "出生于偏远山村，父母早亡，独自一人闯荡修仙界",
        "abilities": "修炼天赋极高，领悟力强，剑道天赋出众",
        "growth_arc": "从山村少年成长为一代宗师",
        "relationships": {"friends": ["张三", "李四", "赵六"], "enemies": ["王五"]},
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:05:00Z"
    }
}
```

**服务端处理流程**:
1. 验证character_id是否存在
2. 验证请求参数
3. 将relationships转换为JSON字符串
4. 将旧版本标记为删除（设置deleted_at）
5. 创建新版本，version递增
6. 保存新版本到数据库
7. 更新关联记录（如果有其他表引用了旧版本，更新为新版本ID）
8. 返回新版本的角色信息

---

#### 3.5.4 删除角色
**接口路径**: `DELETE /api/v1/characters/{character_id}`

**路径参数**:
- `character_id`: 角色ID

**响应示例**:
```json
{
    "code": 200,
    "message": "删除成功",
    "data": null
}
```

**服务端处理流程**:
1. 验证character_id是否存在
2. 执行软删除（设置deleted_at）
3. 保存到数据库
4. 返回成功

---

#### 3.5.5 查询所有角色详情列表
**接口路径**: `GET /api/v1/projects/{project_id}/characters`

**路径参数**:
- `project_id`: 项目ID

**查询参数**:
```
page: 1
page_size: 20
sort_by: created_at
sort_order: desc
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "items": [
            {
                "id": 1,
                "project_id": 1,
                "version": 1,
                "name": "林凡",
                "age": 18,
                "appearance": "身材修长，面容清秀，眼神坚毅",
                "personality": "坚韧不拔，重情重义，富有正义感",
                "background_story": "出生于偏远山村，父母早亡，独自一人闯荡修仙界",
                "abilities": "修炼天赋极高，领悟力强",
                "growth_arc": "从山村少年成长为一代宗师",
                "relationships": {"friends": ["张三", "李四"], "enemies": ["王五"]},
                "created_at": "2026-01-17T10:00:00Z",
                "updated_at": "2026-01-17T10:00:00Z"
            }
        ],
        "total": 1,
        "page": 1,
        "page_size": 20,
        "total_pages": 1
    }
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 解析查询参数
3. 从数据库查询该项目的角色列表（排除已删除的）
4. 应用排序和分页
5. 返回分页结果

---

### 3.6 大纲管理模块

#### 3.6.1 创建大纲
**接口路径**: `POST /api/v1/projects/{project_id}/outlines`

**路径参数**:
- `project_id`: 项目ID

**请求参数**:
```json
{
    "content": "第一章：少年林凡\n\n林凡出生于偏远山村，父母早亡，独自一人闯荡修仙界...",
    "structure": {
        "chapters": [
            {"number": 1, "title": "少年林凡", "summary": "林凡的身世和成长"},
            {"number": 2, "title": "初入宗门", "summary": "林凡加入青云宗"}
        ]
    },
    "is_active": true
}
```

**响应示例**:
```json
{
    "code": 201,
    "message": "创建成功",
    "data": {
        "id": 1,
        "project_id": 1,
        "content": "第一章：少年林凡\n\n林凡出生于偏远山村，父母早亡，独自一人闯荡修仙界...",
        "structure": {
            "chapters": [
                {"number": 1, "title": "少年林凡", "summary": "林凡的身世和成长"},
                {"number": 2, "title": "初入宗门", "summary": "林凡加入青云宗"}
            ]
        },
        "is_active": true,
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 验证请求参数（content必填）
3. 如果is_active为true，将该项目的其他大纲设置为false
4. 将structure转换为JSONB
5. 创建Outline对象
6. 保存到数据库
7. 返回创建的大纲信息

---

#### 3.6.2 获取大纲详情
**接口路径**: `GET /api/v1/outlines/{outline_id}`

**路径参数**:
- `outline_id`: 大纲ID

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "project_id": 1,
        "content": "第一章：少年林凡\n\n林凡出生于偏远山村，父母早亡，独自一人闯荡修仙界...",
        "structure": {
            "chapters": [
                {"number": 1, "title": "少年林凡", "summary": "林凡的身世和成长"},
                {"number": 2, "title": "初入宗门", "summary": "林凡加入青云宗"}
            ]
        },
        "is_active": true,
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证outline_id是否存在
2. 从数据库查询大纲信息
3. 返回大纲详情
4. 如果不存在，返回404

---

#### 3.6.3 更新大纲
**接口路径**: `PUT /api/v1/outlines/{outline_id}`

**路径参数**:
- `outline_id`: 大纲ID

**请求参数**:
```json
{
    "content": "第一章：少年林凡\n\n林凡出生于偏远山村，父母早亡，独自一人闯荡修仙界...",
    "structure": {
        "chapters": [
            {"number": 1, "title": "少年林凡", "summary": "林凡的身世和成长"},
            {"number": 2, "title": "初入宗门", "summary": "林凡加入青云宗"},
            {"number": 3, "title": "宗门试炼", "summary": "林凡参加宗门试炼"}
        ]
    },
    "is_active": false
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "更新成功",
    "data": {
        "id": 1,
        "project_id": 1,
        "content": "第一章：少年林凡\n\n林凡出生于偏远山村，父母早亡，独自一人闯荡修仙界...",
        "structure": {
            "chapters": [
                {"number": 1, "title": "少年林凡", "summary": "林凡的身世和成长"},
                {"number": 2, "title": "初入宗门", "summary": "林凡加入青云宗"},
                {"number": 3, "title": "宗门试炼", "summary": "林凡参加宗门试炼"}
            ]
        },
        "is_active": false,
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:05:00Z"
    }
}
```

**服务端处理流程**:
1. 验证outline_id是否存在
2. 验证请求参数
3. 如果is_active从false变为true，将该项目的其他大纲设置为false
4. 将structure转换为JSONB
5. 更新大纲信息（自动更新updated_at）
6. 保存到数据库
7. 返回更新后的大纲信息

---

#### 3.6.4 删除大纲
**接口路径**: `DELETE /api/v1/outlines/{outline_id}`

**路径参数**:
- `outline_id`: 大纲ID

**响应示例**:
```json
{
    "code": 200,
    "message": "删除成功",
    "data": null
}
```

**服务端处理流程**:
1. 验证outline_id是否存在
2. 执行软删除（设置deleted_at）
3. 保存到数据库
4. 返回成功

---

#### 3.6.5 查询历史大纲记录
**接口路径**: `GET /api/v1/projects/{project_id}/outlines`

**路径参数**:
- `project_id`: 项目ID

**查询参数**:
```
page: 1
page_size: 20
sort_by: created_at
sort_order: desc
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "items": [
            {
                "id": 1,
                "project_id": 1,
                "content": "第一章：少年林凡\n\n林凡出生于偏远山村，父母早亡，独自一人闯荡修仙界...",
                "structure": {
                    "chapters": [
                        {"number": 1, "title": "少年林凡", "summary": "林凡的身世和成长"},
                        {"number": 2, "title": "初入宗门", "summary": "林凡加入青云宗"}
                    ]
                },
                "is_active": true,
                "created_at": "2026-01-17T10:00:00Z",
                "updated_at": "2026-01-17T10:00:00Z"
            }
        ],
        "total": 1,
        "page": 1,
        "page_size": 20,
        "total_pages": 1
    }
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 解析查询参数
3. 从数据库查询该项目的大纲列表（排除已删除的）
4. 应用排序和分页
5. 返回分页结果

---

### 3.7 细纲管理模块

#### 3.7.1 创建细纲
**接口路径**: `POST /api/v1/projects/{project_id}/detailed-outlines`

**路径参数**:
- `project_id`: 项目ID

**请求参数**:
```json
{
    "outline_id": 1,
    "chapter_number": 1,
    "content": "第一章：少年林凡\n\n1. 开场：林凡在山村中独自修炼\n2. 发展：村长告知林凡身世\n3. 转折：林凡决定离开山村闯荡\n4. 结尾：林凡踏上修仙之路"
}
```

**响应示例**:
```json
{
    "code": 201,
    "message": "创建成功",
    "data": {
        "id": 1,
        "project_id": 1,
        "outline_id": 1,
        "version": 1,
        "chapter_number": 1,
        "content": "第一章：少年林凡\n\n1. 开场：林凡在山村中独自修炼\n2. 发展：村长告知林凡身世\n3. 转折：林凡决定离开山村闯荡\n4. 结尾：林凡踏上修仙之路",
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 验证outline_id是否存在（如果提供）
3. 验证请求参数（chapter_number、content必填）
4. 创建DetailedOutline对象
5. 保存到数据库
6. 返回创建的细纲信息

---

#### 3.7.2 获取细纲详情
**接口路径**: `GET /api/v1/detailed-outlines/{detailed_outline_id}`

**路径参数**:
- `detailed_outline_id`: 细纲ID

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "project_id": 1,
        "outline_id": 1,
        "version": 1,
        "chapter_number": 1,
        "content": "第一章：少年林凡\n\n1. 开场：林凡在山村中独自修炼\n2. 发展：村长告知林凡身世\n3. 转折：林凡决定离开山村闯荡\n4. 结尾：林凡踏上修仙之路",
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证detailed_outline_id是否存在
2. 从数据库查询细纲信息
3. 返回细纲详情
4. 如果不存在，返回404

---

#### 3.7.3 更新细纲
**接口路径**: `PUT /api/v1/detailed-outlines/{detailed_outline_id}`

**路径参数**:
- `detailed_outline_id`: 细纲ID

**请求参数**:
```json
{
    "outline_id": 1,
    "chapter_number": 1,
    "content": "第一章：少年林凡（更新）\n\n1. 开场：林凡在山村中独自修炼\n2. 发展：村长告知林凡身世\n3. 转折：林凡决定离开山村闯荡\n4. 结尾：林凡踏上修仙之路，遇到神秘老人"
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "更新成功",
    "data": {
        "id": 2,
        "project_id": 1,
        "outline_id": 1,
        "version": 2,
        "chapter_number": 1,
        "content": "第一章：少年林凡（更新）\n\n1. 开场：林凡在山村中独自修炼\n2. 发展：村长告知林凡身世\n3. 转折：林凡决定离开山村闯荡\n4. 结尾：林凡踏上修仙之路，遇到神秘老人",
        "created_at": "2026-01-17T10:05:00Z",
        "updated_at": "2026-01-17T10:05:00Z"
    }
}
```

**服务端处理流程**:
1. 验证detailed_outline_id是否存在
2. 验证请求参数
3. 将旧版本标记为删除（设置deleted_at）
4. 创建新版本，version递增
5. 保存新版本到数据库
6. 更新关联记录（如果有其他表引用了旧版本，更新为新版本ID）
7. 返回新版本的细纲信息

---

#### 3.7.4 获取细纲详情列表
**接口路径**: `GET /api/v1/projects/{project_id}/detailed-outlines`

**路径参数**:
- `project_id`: 项目ID

**查询参数**:
```
page: 1
page_size: 20
sort_by: chapter_number
sort_order: asc
outline_id: 1（可选，按大纲ID过滤）
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "items": [
            {
                "id": 1,
                "project_id": 1,
                "outline_id": 1,
                "version": 1,
                "chapter_number": 1,
                "content": "第一章：少年林凡\n\n1. 开场：林凡在山村中独自修炼\n2. 发展：村长告知林凡身世\n3. 转折：林凡决定离开山村闯荡\n4. 结尾：林凡踏上修仙之路",
                "created_at": "2026-01-17T10:00:00Z",
                "updated_at": "2026-01-17T10:00:00Z"
            }
        ],
        "total": 1,
        "page": 1,
        "page_size": 20,
        "total_pages": 1
    }
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 解析查询参数
3. 从数据库查询该项目的细纲列表（排除已删除的）
4. 应用过滤、排序和分页
5. 返回分页结果

---

### 3.8 章节管理模块

#### 3.8.1 创建章节
**接口路径**: `POST /api/v1/projects/{project_id}/chapters`

**路径参数**:
- `project_id`: 项目ID

**请求参数**:
```json
{
    "outline_id": 1,
    "detailed_outline_id": 1,
    "chapter_number": 1,
    "title": "第一章：少年林凡",
    "content": "清晨的阳光洒在青云山脚下的一个小村庄里，林凡正在村后的山上修炼..."
}
```

**响应示例**:
```json
{
    "code": 201,
    "message": "创建成功",
    "data": {
        "id": 1,
        "project_id": 1,
        "outline_id": 1,
        "detailed_outline_id": 1,
        "version": 1,
        "chapter_number": 1,
        "title": "第一章：少年林凡",
        "content": "清晨的阳光洒在青云山脚下的一个小村庄里，林凡正在村后的山上修炼...",
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 验证outline_id和detailed_outline_id是否存在（如果提供）
3. 验证请求参数（chapter_number、title必填）
4. 创建Chapter对象
5. 保存到数据库
6. 返回创建的章节信息

---

#### 3.8.2 获取章节详情
**接口路径**: `GET /api/v1/chapters/{chapter_id}`

**路径参数**:
- `chapter_id`: 章节ID

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "project_id": 1,
        "outline_id": 1,
        "detailed_outline_id": 1,
        "version": 1,
        "chapter_number": 1,
        "title": "第一章：少年林凡",
        "content": "清晨的阳光洒在青云山脚下的一个小村庄里，林凡正在村后的山上修炼...",
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证chapter_id是否存在
2. 从数据库查询章节信息
3. 返回章节详情
4. 如果不存在，返回404

---

#### 3.8.3 更新章节
**接口路径**: `PUT /api/v1/chapters/{chapter_id}`

**路径参数**:
- `chapter_id`: 章节ID

**请求参数**:
```json
{
    "outline_id": 1,
    "detailed_outline_id": 1,
    "chapter_number": 1,
    "title": "第一章：少年林凡（更新）",
    "content": "清晨的阳光洒在青云山脚下的一个小村庄里，林凡正在村后的山上修炼。他今年十八岁，身材修长，面容清秀..."
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "更新成功",
    "data": {
        "id": 2,
        "project_id": 1,
        "outline_id": 1,
        "detailed_outline_id": 1,
        "version": 2,
        "chapter_number": 1,
        "title": "第一章：少年林凡（更新）",
        "content": "清晨的阳光洒在青云山脚下的一个小村庄里，林凡正在村后的山上修炼。他今年十八岁，身材修长，面容清秀...",
        "created_at": "2026-01-17T10:05:00Z",
        "updated_at": "2026-01-17T10:05:00Z"
    }
}
```

**服务端处理流程**:
1. 验证chapter_id是否存在
2. 验证请求参数
3. 将旧版本标记为删除（设置deleted_at）
4. 创建新版本，version递增
5. 保存新版本到数据库
6. 更新关联记录（如果有其他表引用了旧版本，更新为新版本ID）
7. 返回新版本的章节信息

---

#### 3.8.4 获取章节详情列表
**接口路径**: `GET /api/v1/projects/{project_id}/chapters`

**路径参数**:
- `project_id`: 项目ID

**查询参数**:
```
page: 1
page_size: 20
sort_by: chapter_number
sort_order: asc
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "items": [
            {
                "id": 1,
                "project_id": 1,
                "outline_id": 1,
                "detailed_outline_id": 1,
                "version": 1,
                "chapter_number": 1,
                "title": "第一章：少年林凡",
                "content": "清晨的阳光洒在青云山脚下的一个小村庄里，林凡正在村后的山上修炼...",
                "created_at": "2026-01-17T10:00:00Z",
                "updated_at": "2026-01-17T10:00:00Z"
            }
        ],
        "total": 1,
        "page": 1,
        "page_size": 20,
        "total_pages": 1
    }
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 解析查询参数
3. 从数据库查询该项目的章节列表（排除已删除的）
4. 应用排序和分页
5. 返回分页结果

---

### 3.9 AI功能模块

#### 3.9.1 API配置管理

##### 3.9.1.1 创建API配置
**接口路径**: `POST /api/v1/ai/api-configs`

**请求参数**:
```json
{
    "provider_name": "openai",
    "api_url": "https://api.openai.com/v1",
    "api_key": "sk-xxxxxxxxxxxx",
    "is_enabled": true
}
```

**响应示例**:
```json
{
    "code": 201,
    "message": "创建成功",
    "data": {
        "id": 1,
        "provider_name": "openai",
        "api_url": "https://api.openai.com/v1",
        "api_key": "sk-********",
        "is_enabled": true,
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证请求参数（provider_name、api_url、api_key必填）
2. 创建AiApiConfig对象
3. 保存到数据库
4. 返回创建的配置信息（api_key部分隐藏）

---

##### 3.9.1.2 获取API配置列表
**接口路径**: `GET /api/v1/ai/api-configs`

**查询参数**:
```
page: 1
page_size: 20
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "items": [
            {
                "id": 1,
                "provider_name": "openai",
                "api_url": "https://api.openai.com/v1",
                "api_key": "sk-********",
                "is_enabled": true,
                "created_at": "2026-01-17T10:00:00Z",
                "updated_at": "2026-01-17T10:00:00Z"
            }
        ],
        "total": 1,
        "page": 1,
        "page_size": 20,
        "total_pages": 1
    }
}
```

**服务端处理流程**:
1. 解析查询参数
2. 从数据库查询API配置列表（排除已删除的）
3. 返回分页结果（api_key部分隐藏）

---

##### 3.9.1.3 更新API配置
**接口路径**: `PUT /api/v1/ai/api-configs/{config_id}`

**路径参数**:
- `config_id`: 配置ID

**请求参数**:
```json
{
    "provider_name": "openai",
    "api_url": "https://api.openai.com/v1",
    "api_key": "sk-yyyyyyyyyyyy",
    "is_enabled": true
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "更新成功",
    "data": {
        "id": 1,
        "provider_name": "openai",
        "api_url": "https://api.openai.com/v1",
        "api_key": "sk-********",
        "is_enabled": true,
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:05:00Z"
    }
}
```

**服务端处理流程**:
1. 验证config_id是否存在
2. 验证请求参数
3. 更新配置信息（自动更新updated_at）
4. 保存到数据库
5. 返回更新后的配置信息

---

##### 3.9.1.4 删除API配置
**接口路径**: `DELETE /api/v1/ai/api-configs/{config_id}`

**路径参数**:
- `config_id`: 配置ID

**响应示例**:
```json
{
    "code": 200,
    "message": "删除成功",
    "data": null
}
```

**服务端处理流程**:
1. 验证config_id是否存在
2. 执行软删除（设置deleted_at）
3. 保存到数据库
4. 返回成功

---

#### 3.9.2 获取模型列表
**接口路径**: `GET /api/v1/ai/api-configs/{config_id}/models`

**路径参数**:
- `config_id`: 配置ID

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "models": [
            {
                "id": "gpt-4",
                "object": "model",
                "owned_by": "openai"
            },
            {
                "id": "gpt-3.5-turbo",
                "object": "model",
                "owned_by": "openai"
            }
        ]
    }
}
```

**服务端处理流程**:
1. 验证config_id是否存在
2. 从数据库获取API配置
3. 调用AI服务商的API获取模型列表
4. 返回模型列表

---

#### 3.9.3 预定义模板配置

##### 3.9.3.1 创建对话模板
**接口路径**: `POST /api/v1/ai/chat-templates`

**请求参数**:
```json
{
    "name": "作家",
    "role_setting": "你是一位经验丰富的小说作家，擅长创作玄幻小说",
    "system_prompt": "作为一位作家，请帮助用户创作小说，提供灵感和建议"
}
```

**响应示例**:
```json
{
    "code": 201,
    "message": "创建成功",
    "data": {
        "id": 1,
        "name": "作家",
        "role_setting": "你是一位经验丰富的小说作家，擅长创作玄幻小说",
        "system_prompt": "作为一位作家，请帮助用户创作小说，提供灵感和建议",
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证请求参数（name必填）
2. 创建AiChatTemplate对象
3. 保存到数据库
4. 返回创建的模板信息

---

##### 3.9.3.2 获取对话模板列表
**接口路径**: `GET /api/v1/ai/chat-templates`

**查询参数**:
```
page: 1
page_size: 20
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "items": [
            {
                "id": 1,
                "name": "作家",
                "role_setting": "你是一位经验丰富的小说作家，擅长创作玄幻小说",
                "system_prompt": "作为一位作家，请帮助用户创作小说，提供灵感和建议",
                "created_at": "2026-01-17T10:00:00Z",
                "updated_at": "2026-01-17T10:00:00Z"
            }
        ],
        "total": 1,
        "page": 1,
        "page_size": 20,
        "total_pages": 1
    }
}
```

**服务端处理流程**:
1. 解析查询参数
2. 从数据库查询模板列表（排除已删除的）
3. 返回分页结果

---

#### 3.9.4 普通对话功能

##### 3.9.4.1 创建对话会话
**接口路径**: `POST /api/v1/ai/chat-sessions`

**请求参数**:
```json
{
    "template_id": 1,
    "api_config_id": 1,
    "session_name": "关于新角色的讨论"
}
```

**响应示例**:
```json
{
    "code": 201,
    "message": "创建成功",
    "data": {
        "id": 1,
        "template_id": 1,
        "api_config_id": 1,
        "session_name": "关于新角色的讨论",
        "created_at": "2026-01-17T10:00:00Z",
        "updated_at": "2026-01-17T10:00:00Z"
    }
}
```

**服务端处理流程**:
1. 验证请求参数（api_config_id必填）
2. 验证template_id和api_config_id是否存在
3. 创建AiChatSession对象
4. 保存到数据库
5. 返回创建的会话信息

---

##### 3.9.4.2 发送消息
**接口路径**: `POST /api/v1/ai/chat-sessions/{session_id}/messages`

**路径参数**:
- `session_id`: 会话ID

**请求参数**:
```json
{
    "model_name": "gpt-4",
    "content": "帮我设计一个主角角色"
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "user_message": {
            "id": 1,
            "session_id": 1,
            "role": "user",
            "content": "帮我设计一个主角角色",
            "created_at": "2026-01-17T10:00:00Z"
        },
        "assistant_message": {
            "id": 2,
            "session_id": 1,
            "role": "assistant",
            "content": "好的，我来帮你设计一个主角角色。首先，我们需要确定主角的基本信息...",
            "created_at": "2026-01-17T10:00:05Z"
        }
    }
}
```

**服务端处理流程**:
1. 验证session_id是否存在
2. 验证请求参数（content必填）
3. 获取会话信息和对话模板（如果有）
4. 查询该会话的历史消息
5. 构建消息列表（包括系统提示词、历史消息、当前用户消息）
6. 调用AI API获取回复
7. 保存用户消息和AI回复到数据库
8. 返回用户消息和AI回复

---

##### 3.9.4.3 获取对话历史
**接口路径**: `GET /api/v1/ai/chat-sessions/{session_id}/messages`

**路径参数**:
- `session_id`: 会话ID

**查询参数**:
```
page: 1
page_size: 50
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "items": [
            {
                "id": 1,
                "session_id": 1,
                "role": "user",
                "content": "帮我设计一个主角角色",
                "created_at": "2026-01-17T10:00:00Z"
            },
            {
                "id": 2,
                "session_id": 1,
                "role": "assistant",
                "content": "好的，我来帮你设计一个主角角色。首先，我们需要确定主角的基本信息...",
                "created_at": "2026-01-17T10:00:05Z"
            }
        ],
        "total": 2,
        "page": 1,
        "page_size": 50,
        "total_pages": 1
    }
}
```

**服务端处理流程**:
1. 验证session_id是否存在
2. 解析查询参数
3. 从数据库查询该会话的消息列表
4. 应用分页
5. 返回分页结果

---

#### 3.9.5 灵感生成器
**接口路径**: `POST /api/v1/ai/inspiration-generator`

**请求参数**:
```json
{
    "api_config_id": 1,
    "input": "一个关于修仙的故事",
    "count": 3
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "inspirations": [
            {
                "type": "plot",
                "content": "一个山村少年意外获得上古传承，从此踏上修仙之路，历经磨难最终成为一代宗师"
            },
            {
                "type": "character",
                "content": "主角：林凡，18岁，出身贫寒，性格坚韧，拥有罕见的混沌灵根"
            },
            {
                "type": "plot",
                "content": "主角在探索秘境时发现一个被封印的神秘老人，老人传授他失传已久的剑道"
            }
        ]
    }
}
```

**服务端处理流程**:
1. 验证请求参数（api_config_id、input必填）
2. 获取API配置
3. 构建AI提示词（灵感生成器专用）
4. 调用AI API生成灵感
5. 解析AI返回结果
6. 返回生成的灵感列表

---

#### 3.9.6 世界观生成器
**接口路径**: `POST /api/v1/ai/worldview-generator`

**请求参数**:
```json
{
    "api_config_id": 1,
    "project_id": 1
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "era_background": "古代修仙时代，万族林立，强者如云",
        "geography": "九州大陆，分为东、南、西、北、中五大区域，每区域各有特色",
        "social_structure": "宗门、家族、散修三级体系，宗门势力最大",
        "culture_customs": "崇尚实力，弱肉强食，以武为尊",
        "internal_rules": "炼气、筑基、金丹、元婴、化神五大境界，每境界又分初期、中期、后期"
    }
}
```

**服务端处理流程**:
1. 验证请求参数（api_config_id、project_id必填）
2. 获取API配置和项目信息
3. 构建AI提示词（世界观生成器专用，包含项目信息）
4. 调用AI API生成世界观
5. 解析AI返回结果
6. 返回生成的世界观信息

---

#### 3.9.7 角色生成器
**接口路径**: `POST /api/v1/ai/character-generator`

**请求参数**:
```json
{
    "api_config_id": 1,
    "project_id": 1,
    "character_type": "protagonist"
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "name": "林凡",
        "age": 18,
        "appearance": "身材修长，面容清秀，眼神坚毅，气质沉稳",
        "personality": "坚韧不拔，重情重义，富有正义感，不畏强权",
        "background_story": "出生于偏远山村，父母早亡，由村长抚养长大，自幼展现出惊人的修炼天赋",
        "abilities": "修炼天赋极高，领悟力强，剑道天赋出众，拥有罕见的混沌灵根",
        "growth_arc": "从山村少年成长为一代宗师，历经磨难，最终证道成仙",
        "relationships": {
            "friends": [],
            "enemies": [],
            "mentors": []
        }
    }
}
```

**服务端处理流程**:
1. 验证请求参数（api_config_id、project_id必填）
2. 获取API配置、项目信息和激活的世界观
3. 构建AI提示词（角色生成器专用，包含项目信息和世界观）
4. 调用AI API生成角色
5. 解析AI返回结果
6. 返回生成的角色信息

---

#### 3.9.8 大纲生成器
**接口路径**: `POST /api/v1/ai/outline-generator`

**请求参数**:
```json
{
    "api_config_id": 1,
    "project_id": 1,
    "character_ids": [1, 2]
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "content": "这是一部关于修仙的玄幻小说，讲述了一个山村少年林凡的成长故事...",
        "structure": {
            "chapters": [
                {
                    "number": 1,
                    "title": "少年林凡",
                    "summary": "林凡的身世和成长，展现他的天赋和性格"
                },
                {
                    "number": 2,
                    "title": "初入宗门",
                    "summary": "林凡加入青云宗，开始正式的修仙之路"
                }
            ]
        }
    }
}
```

**服务端处理流程**:
1. 验证请求参数（api_config_id、project_id必填）
2. 获取API配置、项目信息、激活的世界观和指定角色
3. 构建AI提示词（大纲生成器专用，包含项目信息、世界观和角色）
4. 调用AI API生成大纲
5. 解析AI返回结果
6. 返回生成的大纲信息

---

#### 3.9.9 细纲生成器
**接口路径**: `POST /api/v1/ai/detailed-outline-generator`

**请求参数**:
```json
{
    "api_config_id": 1,
    "project_id": 1,
    "outline_id": 1,
    "chapter_count": 10
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "detailed_outlines": [
            {
                "chapter_number": 1,
                "content": "第一章：少年林凡\n\n1. 开场：林凡在山村中独自修炼，展现他的天赋\n2. 发展：村长告知林凡身世，原来他父母曾是修仙者\n3. 转折：林凡决定离开山村，踏上修仙之路\n4. 结尾：林凡遇到神秘老人，老人看出他的潜力"
            },
            {
                "chapter_number": 2,
                "content": "第二章：初入宗门\n\n1. 开场：林凡来到青云宗山门\n2. 发展：通过测试，成为外门弟子\n3. 转折：在宗门中遇到第一个朋友\n4. 结尾：开始正式的修仙修炼"
            }
        ]
    }
}
```

**服务端处理流程**:
1. 验证请求参数（api_config_id、project_id、outline_id必填）
2. 获取API配置、项目信息、激活的世界观、大纲和角色
3. 构建AI提示词（细纲生成器专用，包含项目综合信息）
4. 调用AI API生成细纲
5. 解析AI返回结果
6. 返回生成的细纲列表

---

#### 3.9.10 章节生成器
**接口路径**: `POST /api/v1/ai/chapter-generator`

**请求参数**:
```json
{
    "api_config_id": 1,
    "project_id": 1,
    "detailed_outline_id": 1,
    "context_chapter_count": 3
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "chapter_number": 1,
        "title": "第一章：少年林凡",
        "content": "清晨的阳光洒在青云山脚下的一个小村庄里，林凡正在村后的山上修炼。他今年十八岁，身材修长，面容清秀，眼神坚毅...\n\n（完整章节内容，约3000字）"
    }
}
```

**服务端处理流程**:
1. 验证请求参数（api_config_id、project_id、detailed_outline_id必填）
2. 获取API配置、项目信息、激活的世界观、细纲和前几章内容
3. 构建AI提示词（章节生成器专用，包含项目信息、上下文和细纲）
4. 调用AI API生成章节内容
5. 解析AI返回结果
6. 返回生成的章节信息

---

### 3.10 数据导出功能

#### 3.10.1 导出为纯文本
**接口路径**: `GET /api/v1/projects/{project_id}/export`

**路径参数**:
- `project_id`: 项目ID

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "content": "小说名称：我的第一部小说\n主题：修仙世界\n类型：玄幻\n\n=== 世界观 ===\n时代背景：古代修仙时代\n地理环境：九州大陆...\n\n=== 角色列表 ===\n1. 林凡\n   年龄：18岁\n   外貌：身材修长，面容清秀...\n\n=== 章节内容 ===\n第一章：少年林凡\n清晨的阳光洒在青云山脚下的一个小村庄里...\n\n第二章：初入宗门\n林凡来到青云宗山门..."
    }
}
```

**服务端处理流程**:
1. 验证project_id是否存在
2. 获取项目信息、激活的世界观、角色列表和章节列表
3. 按照章节顺序组织内容
4. 生成纯文本格式
5. 返回导出内容

---

## 4. 服务端处理流程详细说明

### 4.1 请求处理流程

```
1. 接收HTTP请求
   ↓
2. 路由分发到对应的处理函数
   ↓
3. 参数验证（Pydantic模型）
   ↓
4. 业务逻辑处理
   ↓
5. 数据库操作（SQLAlchemy ORM）
   ↓
6. AI API调用（如果需要）
   ↓
7. 响应数据封装
   ↓
8. 返回HTTP响应
```

### 4.2 数据库操作流程

```
1. 创建数据库会话（Session）
   ↓
2. 执行查询或操作
   ↓
3. 提交事务（commit）
   ↓
4. 关闭会话（close）
   ↓
5. 异常处理（rollback）
```

### 4.3 AI调用流程

```
1. 获取API配置
   ↓
2. 解密API Key
   ↓
3. 构建提示词（Prompt）
   ↓
4. 调用AI API
   ↓
5. 处理响应
   ↓
6. 解析结果
   ↓
7. 返回数据
```

### 4.4 错误处理流程

```
1. 捕获异常
   ↓
2. 记录日志
   ↓
3. 判断异常类型
   ↓
4. 返回错误响应
   - 参数错误：400
   - 资源不存在：404
   - 服务器错误：500
```

---

## 5. 项目结构设计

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

---

## 6. 核心代码示例

### 6.1 数据库模型示例（novel_project.py）

```python
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from backend.app.database import Base

class NovelProject(Base):
    """
    小说项目模型
    
    用于存储小说项目的基本信息，包括项目名称、主题、类型等
    """
    __tablename__ = "novel_projects"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="项目ID")
    
    # 基本信息
    name = Column(String(255), nullable=False, comment="项目名称")
    theme = Column(Text, comment="主题设定")
    genre = Column(String(100), comment="小说类型")
    description = Column(Text, comment="项目描述")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")
    deleted_at = Column(DateTime(timezone=True), comment="删除时间（软删除）")
```

### 6.2 Pydantic Schema示例（novel_project.py）

```python
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class NovelProjectCreate(BaseModel):
    """
    创建小说项目的请求模型
    """
    name: str = Field(..., description="项目名称", min_length=1, max_length=255)
    theme: Optional[str] = Field(None, description="主题设定")
    genre: Optional[str] = Field(None, description="小说类型", max_length=100)
    description: Optional[str] = Field(None, description="项目描述")

class NovelProjectUpdate(BaseModel):
    """
    更新小说项目的请求模型
    """
    name: Optional[str] = Field(None, description="项目名称", min_length=1, max_length=255)
    theme: Optional[str] = Field(None, description="主题设定")
    genre: Optional[str] = Field(None, description="小说类型", max_length=100)
    description: Optional[str] = Field(None, description="项目描述")

class NovelProjectResponse(BaseModel):
    """
    小说项目的响应模型
    """
    id: int
    name: str
    theme: Optional[str]
    genre: Optional[str]
    description: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
```

### 6.3 API路由示例（projects.py）

```python
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from backend.app.database import get_db
from backend.app.schemas.novel_project import NovelProjectCreate, NovelProjectUpdate, NovelProjectResponse
from backend.app.services.project_service import ProjectService

router = APIRouter(prefix="/api/v1/projects", tags=["小说项目管理"])

@router.post("", response_model=NovelProjectResponse, status_code=201)
def create_project(
    project_data: NovelProjectCreate,
    db: Session = Depends(get_db)
):
    """
    创建小说项目
    
    Args:
        project_data: 项目数据
        db: 数据库会话
    
    Returns:
        NovelProjectResponse: 创建的项目信息
    """
    service = ProjectService(db)
    return service.create_project(project_data)

@router.get("/{project_id}", response_model=NovelProjectResponse)
def get_project(
    project_id: int,
    db: Session = Depends(get_db)
):
    """
    获取项目详情
    
    Args:
        project_id: 项目ID
        db: 数据库会话
    
    Returns:
        NovelProjectResponse: 项目详情
    
    Raises:
        HTTPException: 项目不存在时返回404
    """
    service = ProjectService(db)
    project = service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="项目不存在")
    return project
```

### 6.4 服务层示例（project_service.py）

```python
from sqlalchemy.orm import Session
from backend.app.models.novel_project import NovelProject
from backend.app.schemas.novel_project import NovelProjectCreate, NovelProjectUpdate

class ProjectService:
    """
    小说项目服务类
    
    负责处理小说项目相关的业务逻辑
    """
    
    def __init__(self, db: Session):
        """
        初始化服务
        
        Args:
            db: 数据库会话
        """
        self.db = db
    
    def create_project(self, project_data: NovelProjectCreate) -> NovelProject:
        """
        创建小说项目
        
        Args:
            project_data: 项目数据
        
        Returns:
            NovelProject: 创建的项目
        """
        # 创建项目对象
        project = NovelProject(**project_data.model_dump())
        
        # 保存到数据库
        self.db.add(project)
        self.db.commit()
        self.db.refresh(project)
        
        return project
    
    def get_project(self, project_id: int) -> Optional[NovelProject]:
        """
        获取项目详情
        
        Args:
            project_id: 项目ID
        
        Returns:
            Optional[NovelProject]: 项目对象，不存在则返回None
        """
        return self.db.query(NovelProject).filter(
            NovelProject.id == project_id,
            NovelProject.deleted_at.is_(None)
        ).first()
```

---

## 7. 部署说明

### 7.1 环境要求
- Python 3.11+
- PostgreSQL 14+
- pip

### 7.2 安装步骤

1. 克隆项目
```bash
git clone <repository-url>
cd ai_novel_v2/backend
```

2. 创建虚拟环境
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

3. 安装依赖
```bash
pip install -r requirements.txt
```

4. 配置环境变量
```bash
cp .env.example .env
# 编辑.env文件，配置数据库连接和AI API Key
```

5. 初始化数据库
```bash
alembic upgrade head
```

6. 启动服务
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

7. 访问API文档
```
http://localhost:8000/docs
```

### 7.3 测试

运行所有测试：
```bash
pytest
```

运行特定测试：
```bash
pytest tests/test_projects.py
```

查看测试覆盖率：
```bash
pytest --cov=app --cov-report=html
```

---

## 8. 安全考虑

### 8.1 输入验证
- 使用Pydantic进行请求参数验证
- 防止SQL注入（使用ORM）
- 防止XSS攻击（转义输出）

### 8.2 日志记录
- 记录所有API请求
- 不记录敏感信息（API Key、密码等）
- 记录错误和异常

---

## 9. 待确认事项

1. **AI生成超时设置**: 建议设置为60秒
2. **AI重试策略**: 建议最多重试3次，每次间隔5秒
3. **分页默认值**: 建议默认每页20条，最大100条
4. **是否支持Docker部署**: 待确认

---

**文档版本**: 1.0
**创建日期**: 2026-01-17
**最后更新**: 2026-01-17