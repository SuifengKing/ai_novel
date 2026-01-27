# AI小说创作工具后端 - 技术方案补充文档

## 1. 文档概述

### 1.1 文档目的
本文档是对《0002-tech-implementation-plan.md》技术方案的补充,详细描述后端系统的功能增强、bug修复和提示词优化。这些修改基于用户在项目开发过程中提出的实际需求和发现的问题。

### 1.2 修改背景
随着项目开发的推进,发现原有技术方案存在以下不足:
- AI生成器缺乏灵活性,用户无法自定义提示词
- AI调用结果未统一记录,无法追溯和分析
- 缺少场景生成功能
- 部分生成器存在bug,如角色生成未使用激活的世界观
- 提示词需要根据新的Prompt模板进行优化
- 细纲和章节生成功能需要增强灵活性

本文档旨在解决上述问题,完善后端技术方案。

### 1.3 修改记录
- **2026-01-27**: 章节生成器参数调整
  - 将 `detailed_outline_id` 参数改为 `chapter_number` 参数
  - 修改原因: 根据章节序号直接查询细纲更符合业务逻辑,简化前端调用

- **2026-01-27**: 章节生成器返回结构调整
  - `ChapterGeneratorResponse` 简化为只返回 `content` 字段
  - 直接返回纯文本内容,不返回结构化数据
  - 修改原因: 简化接口,保持AI生成内容的原样

- **2026-01-27**: 章节生成器Prompt信息完整性优化
  - 添加大纲信息到Prompt中,获取项目激活的大纲
  - 添加场景列表到Prompt中,获取项目的所有场景
  - 添加角色列表到Prompt中,获取项目的所有角色
  - 修改原因: 为AI生成提供完整的项目上下文,确保生成内容符合设定

- **2026-01-27**: 章节生成器Prompt结构优化
  - 将剧情规划部分改为独立的三级标题结构
  - 大纲、细纲、后续规划各自独立成块
  - 修改原因: 支持Markdown格式的详细内容,结构更清晰

- **2026-01-27**: 章节生成器custom_prompt传递修复
  - 修复路由层未传递custom_prompt参数的问题
  - 修改原因: 确保用户自定义提示词能够正确传递到AI服务

---

## 2. 数据库设计变更

### 2.1 新增AI调用记录表 (ai_call_records)

#### 2.1.1 表结构设计

**表名**: `ai_call_records`

**字段列表**:

| 字段名 | 类型 | 必填 | 说明 |
|--------|------|------|------|
| id | SERIAL | 是 | 主键，自增 |
| api_config_id | INTEGER | 是 | 使用的AI API配置ID |
| project_id | INTEGER | 否 | 关联的项目ID（普通对话可能没有） |
| call_type | VARCHAR(50) | 是 | 调用类型（chat/inspiration/worldview/character/scene/outline/detailed_outline/chapter） |
| model_name | VARCHAR(100) | 是 | 使用的模型名称 |
| ai_response_raw | TEXT | 否 | AI返回的原始响应内容 |
| prompt_used | TEXT | 否 | 实际使用的完整提示词 |
| status | VARCHAR(20) | 是 | 调用状态（success-成功、parse_failed-解析失败、failed-失败、timeout-超时） |
| error_message | TEXT | 否 | 错误信息（如果失败） |
| prompt_tokens | INTEGER | 否 | 提示词使用的token数量 |
| completion_tokens | INTEGER | 否 | 完成内容使用的token数量 |
| total_tokens | INTEGER | 否 | 总共使用的token数量 |
| duration_ms | INTEGER | 否 | 调用耗时（毫秒） |
| created_at | TIMESTAMP | 是 | 创建时间 |

**索引设计**:
- `idx_ai_call_records_api_config_id` (api_config_id)
- `idx_ai_call_records_project_id` (project_id)
- `idx_ai_call_records_call_type` (call_type)
- `idx_ai_call_records_created_at` (created_at)
- `idx_ai_call_records_status` (status)

```sql
CREATE TABLE ai_call_records (
    id SERIAL PRIMARY KEY,
    api_config_id INTEGER NOT NULL COMMENT '使用的AI API配置ID',
    project_id INTEGER COMMENT '关联的项目ID（可选）',
    call_type VARCHAR(50) NOT NULL COMMENT '调用类型（chat-普通对话、inspiration-灵感生成、worldview-世界观生成、character-角色生成、scene-场景生成、outline-大纲生成、detailed_outline-细纲生成、chapter-章节生成）',
    model_name VARCHAR(100) NOT NULL COMMENT '使用的模型名称',
    ai_response_raw TEXT COMMENT 'AI返回的原始响应内容',
    prompt_used TEXT COMMENT '实际使用的完整提示词',
    status VARCHAR(20) NOT NULL COMMENT '调用状态（success-成功、parse_failed-解析失败、failed-失败、timeout-超时）',
    error_message TEXT COMMENT '错误信息（如果失败）',
    prompt_tokens INTEGER COMMENT '提示词使用的token数量',
    completion_tokens INTEGER COMMENT '完成内容使用的token数量',
    total_tokens INTEGER COMMENT '总共使用的token数量',
    duration_ms INTEGER COMMENT '调用耗时（毫秒）',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间'
);

-- 索引
CREATE INDEX idx_ai_call_records_api_config_id ON ai_call_records(api_config_id);
CREATE INDEX idx_ai_call_records_project_id ON ai_call_records(project_id);
CREATE INDEX idx_ai_call_records_call_type ON ai_call_records(call_type);
CREATE INDEX idx_ai_call_records_created_at ON ai_call_records(created_at);
CREATE INDEX idx_ai_call_records_status ON ai_call_records(status);
```

**设计说明**:
- 该表独立于`ai_chat_messages`表，用于记录所有AI调用，包括生成器调用
- `prompt_used`字段记录完整的提示词，包含角色设定、任务、约束等所有信息
- 只保留原始响应，便于调试和分析
- 支持token统计和耗时统计，便于成本分析和性能优化
- token消耗分为prompt_tokens、completion_tokens和total_tokens三个字段，便于精确分析

---

### 2.2 修改世界观表 (worldviews)

#### 2.2.1 新增字段

```sql
-- 新增others字段
ALTER TABLE worldviews ADD COLUMN others TEXT COMMENT '其他信息（用于AI结构化输出的额外内容）';
```

**字段说明**:
- `others`: 其他信息,用于存储AI结构化输出时无法归类到现有字段的内容

---

### 2.3 修改角色表 (characters)

#### 2.3.1 新增字段

```sql
-- 新增others字段
ALTER TABLE characters ADD COLUMN others TEXT COMMENT '其他信息（用于AI结构化输出的额外内容）';
```

**字段说明**:
- `others`: 其他信息,用于存储AI结构化输出时无法归类到现有字段的内容

---

### 2.4 修改场景表 (scenes)

#### 2.4.1 新增字段

```sql
-- 新增others字段
ALTER TABLE scenes ADD COLUMN others TEXT COMMENT '其他信息（用于AI结构化输出的额外内容）';
```

**字段说明**:
- `others`: 其他信息,用于存储AI结构化输出时无法归类到现有字段的内容

---

### 2.5 修改细纲表 (detailed_outlines)

#### 2.5.1 字段变更

```sql
-- 将chapter_number改为可选字段
ALTER TABLE detailed_outlines ALTER COLUMN chapter_number DROP NOT NULL;
```

**字段说明**:
- `chapter_number`: 章节序号,改为可选字段,因为细纲可能一次性生成多个章节,不需要强制绑定单个章节序号

---

### 2.6 数据库关系图更新

```
novel_projects (小说项目)
    ├── worldviews (世界观) [1:N]
    ├── scenes (场景) [1:N]
    ├── characters (角色) [1:N]
    ├── outlines (大纲) [1:N,通过is_active标记激活]
    ├── detailed_outlines (细纲) [1:N]
    │       └── chapters (章节) [1:N]
    └── chapters (章节) [1:N]

ai_api_configs (AI配置)
    ├── ai_call_records (AI调用记录) [1:N]
    └── ai_chat_sessions (对话会话) [1:N]
            ├── ai_chat_templates (对话模板) [N:1]
            └── ai_chat_messages (对话消息) [1:N]
```

---

## 3. 新增功能详细设计

### 3.1 AI生成器自定义提示词

#### 3.1.1 功能描述
允许用户在调用AI生成器时,添加自定义的提示词,以增强生成结果的个性化和准确性。

#### 3.1.2 实现方案

**修改Schema文件** (`backend/app/schemas/ai_generator.py`):

为所有生成器请求模型添加`custom_prompt`字段:

```python
class InspirationGeneratorRequest(BaseModel):
    """灵感生成器请求模型"""
    model_config = ConfigDict(protected_namespaces=())

    api_config_id: int = Field(..., description="AI配置ID")
    input: str = Field(..., min_length=1, description="用户输入的想法或关键词（本质上就是自定义提示词）")
    count: int = Field(3, ge=1, le=10, description="需要生成的灵感数量")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")

class WorldviewGeneratorRequest(BaseModel):
    """世界观生成器请求模型"""
    model_config = ConfigDict(protected_namespaces=())
    
    api_config_id: int = Field(..., description="AI配置ID")
    project_id: int = Field(..., description="项目ID")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")

class CharacterGeneratorRequest(BaseModel):
    """角色生成器请求模型"""
    model_config = ConfigDict(protected_namespaces=())

    api_config_id: int = Field(..., description="AI配置ID")
    project_id: int = Field(..., description="项目ID")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")
    # 注意：系统会自动获取项目的已有角色作为参考，无需手动传入character_type

class OutlineGeneratorRequest(BaseModel):
    """大纲生成器请求模型"""
    model_config = ConfigDict(protected_namespaces=())

    api_config_id: int = Field(..., description="AI配置ID")
    project_id: int = Field(..., description="项目ID")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")
    # 注意：系统会自动获取项目的所有角色，无需手动传入character_ids

class DetailedOutlineGeneratorRequest(BaseModel):
    """细纲生成器请求模型"""
    model_config = ConfigDict(protected_namespaces=())

    api_config_id: int = Field(..., description="AI配置ID")
    project_id: int = Field(..., description="项目ID")
    chapter_count: Optional[int] = Field(None, ge=1, le=50, description="需要生成的章节数量（可选）")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")
    # 注意：系统会自动获取项目激活的大纲，无需手动传入outline_id

class ChapterGeneratorRequest(BaseModel):
    """章节生成器请求模型"""
    model_config = ConfigDict(protected_namespaces=())

    api_config_id: int = Field(..., description="AI配置ID")
    project_id: int = Field(..., description="项目ID")
    chapter_number: int = Field(..., ge=1, description="章节序号")
    context_chapter_count: int = Field(3, ge=0, le=10, description="需要包含的前几章数量")
    future_outline_count: int = Field(3, ge=0, le=10, description="需要包含的后续细纲数量")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")
```

**修改PromptBuilder** (`backend/app/utils/prompt_builder.py`):

为所有prompt构建方法添加自定义提示词支持:

```python
@staticmethod
def build_worldview_prompt(project_info: dict, custom_prompt: Optional[str] = None) -> str:
    """
    构建世界观生成器的提示词
    
    Args:
        project_info: 项目信息字典
        custom_prompt: 自定义提示词
        
    Returns:
        str: 构建好的提示词
    """
    # 基础提示词
    base_prompt = f"""# Role (角色设定)
你是一位金牌网文世界观架构师。你擅长构建逻辑严密、细节丰富,且能够完美支撑数百万字长篇连载的世界观。你深知网文世界观的核心不在于"有多宏大",而在于"能产生多少冲突"和"是否能支撑主角的升级变强"。

# Context (背景)
我已构思好小说的灵感,现在需要你基于以下核心信息,搭建一套完整的世界观设定。

# Input Data (输入数据)
- **小说名称**: {project_info.get('name', '未命名')}
- **主题设定**: {project_info.get('theme', '未指定')}
- **小说类型**: {project_info.get('genre', '未指定')}
- **灵感详情描述**: {project_info.get('description', '未指定')}

# Task (任务)
请根据输入信息,构建一个结构化的世界观。重点在于:**社会阶级的矛盾、力量体系的成长性、以及资源分配的争夺逻辑**。

# Constraints (输出要求)
请严格按照以下Markdown格式输出。如果某模块确实不适用该类型,请填写"[该类型不适用]"。

## 1. 时代背景
- **当前纪元与氛围**: 用一句话概括时代基调
- **关键历史节点**: 列出3个影响当今世界格局的历史事件
- **核心矛盾**: 当前时代最大的社会危机或对立是什么?

## 2. 地理环境 (服务于地图换挡)
- **世界版图**: 简述宏观布局
- **新手村 (开局地图)**: 详细描述主角出发地点
- **高级区域 (后期地图)**: 列出1-2个高等级区域
- **禁地/险地**: 列出3个高风险高回报的特殊区域

## 3. 社会结构与势力 (服务于冲突与打脸)
- **金字塔阶层**: 描述社会的分层逻辑
- **核心资源与经济**: 通用货币和核心战略资源
- **主要势力**: 列出3个核心势力

## 4. 内部逻辑规则 (核心重点)
### 力量/修炼体系表格
根据小说类型展开,请用表格形式列出等级体系

| 等级阶段 | 名称 | 核心能力特征 | 社会地位/待遇 | 晋升关键条件/瓶颈 |
| :--- | :--- | :--- | :--- | :--- |

### 特殊规则与金手指适配
- **力量限制/代价**: 使用力量的代价是什么?
- **克制关系**: 是否存在属性/流派克制?
- **金手指定位**: 解释主角的金手指在这个规则体系下的"Bug"之处

## 5. 文化风俗与禁忌 (服务于剧情钩子)
- **潜规则/禁忌**: 列出2条这个世界的"铁律"或"禁忌"
- **信仰/价值观**: 人们崇拜什么?鄙视什么?

## 6. 长线伏笔与扩展 (服务于百万字连载)
- **世界终极秘密**: 埋藏一个关于世界起源或真相的悬念
- **规则漏洞**: 当前世界体系中存在的逻辑漏洞
- **待扩展领域**: 后期可以引入的新地图或新体系方向
"""
    
    # 如果有自定义提示词,追加到基础提示词后
    if custom_prompt:
        base_prompt += f"\n\n# Custom Requirements (自定义要求)\n{custom_prompt}"
    
    return base_prompt
```

#### 3.1.3 服务端处理流程

1. 接收请求参数,包括custom_prompt
2. 构建基础提示词
3. 如果有custom_prompt,追加到基础提示词
4. 调用AI API
5. 记录AI调用记录
6. 返回生成结果

---

### 3.2 场景生成功能

#### 3.2.1 功能描述
添加场景生成功能,根据项目信息、世界观和用户提示,生成详细的场景设定。

#### 3.2.2 实现方案

**新增Schema** (`backend/app/schemas/ai_generator.py`):

```python
class SceneGeneratorRequest(BaseModel):
    """
    场景生成器请求模型
    
    用于验证场景生成器的请求参数
    
    Attributes:
        api_config_id: AI配置ID,必填
        project_id: 项目ID,必填
        model_name: 模型名称,可选,默认为gpt-3.5-turbo
        custom_prompt: 自定义提示词,可选（用于指定具体要生成的场景描述或额外要求）
    """
    model_config = ConfigDict(protected_namespaces=())
    
    api_config_id: int = Field(..., description="AI配置ID")
    project_id: int = Field(..., description="项目ID")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词（用于指定具体要生成的场景描述或额外要求）")


class SceneGeneratorResponse(BaseModel):
    """
    场景生成器响应模型
    
    用于返回场景生成结果
    
    Attributes:
        scene: 场景对象
    """
    scene: Dict[str, Any] = Field(..., description="场景对象")
```

**新增PromptBuilder方法** (`backend/app/utils/prompt_builder.py`):

```python
@staticmethod
def build_scene_prompt(project: 'NovelProject', worldview: 'Worldview', existing_scenes: List['Scene'], custom_prompt: Optional[str] = None) -> str:
    """
    构建场景生成器的提示词
    
    Args:
        project_info: 项目信息字典
        worldview: 世界观信息字典
        existing_scenes: 已有场景列表
        custom_prompt: 自定义提示词（用于指定具体要生成的场景描述或额外要求）
        
    Returns:
        str: 构建好的提示词
    """
    # 构建已有场景列表
    existing_scenes_str = ""
    if existing_scenes:
        existing_scenes_str = "\n".join([f"- {scene.get('name', '未命名')}: {scene.get('description', '')}" for scene in existing_scenes])
    
    # 基础提示词
    base_prompt = f"""# Role (角色设定)
你是一位精通空间叙事与概念设计的资深网文场景架构师。你深知场景不仅是故事发生的地点,更是**剧情的催化剂**、**氛围的营造者**以及**世界观的缩影**。你能够设计出既有宏大视觉冲击力,又有严密内部逻辑和生态规则的独特场景。

# Context (背景信息)
请仔细阅读以下长篇小说的基础设定,这将是我们设计场景的基石:
- **小说名称**: {project_info.get('name', '未命名')}
- **主题设定**: {project_info.get('theme', '未指定')}
- **小说类型**: {project_info.get('genre', '未指定')}
- **灵感详情描述**: {project_info.get('description', '未指定')}
- **世界观设定**: {worldview.get('era_background', '')}
- **已有场景列表**: {existing_scenes_str if existing_scenes_str else '无'}

# Task (任务)
根据【用户的提示信息】生成场景设计方案。
**逻辑判断**:
- 如果【用户提示信息】为空,请设计 **3个关键场景**(建议组合:**1个初始核心场景** + **1个中期的冲突/探险场景** + **1个高等级/终极场景**),形成地图推演。
- 如果【用户提示信息】指定了具体场景(如"设计一个充满机关的地下遗迹"),则对该场景进行**单点深度设计**。

# Constraints (创作约束)
1.  **世界观一致性**: 场景的科技/魔法水平、建筑风格必须符合世界观。
2.  **独特性与记忆点**: 每个场景必须有一个独一无二的"核心特征"(如重力反转、悬浮建筑、特殊的生态系统),拒绝同质化。
3.  **逻辑关联**: 如果有【已有场景列表】,必须明确新场景与旧场景的关系(如:地理相邻、传送连接、敌对势力据点)。
4.  **功能性**: 场景必须能承载剧情功能(如:提供资源、制造危机、揭示秘密)。

# Output Structure (输出结构)
请严格按照以下Markdown格式输出。如果是批量生成,请为每个场景重复以下结构。

---
## [场景 1/2/3]: [场景名称]

### 1. 场景名称
**[场景全名]**(可附带别名、古称或代号)

### 2. 场景类型
[选择:起始城市 / 势力据点 / 野外禁地 / 秘境副本 / 特殊位面 / 交通枢纽]

### 3. 场景详细信息
请使用Markdown格式,从以下维度展开:

#### 3.1 概览与定位
- **地理坐标**: 在世界地图中的具体位置,以及与已有场景的相对关系。
- **整体氛围**: 用一句话概括场景给人的直观感受。
- **环境特征**: 气候、天象、光照条件等。

#### 3.2 视觉与建筑 (Focus: 感官描写)
- **建筑风格**: 详细描述建筑材质、结构特点。
- **标志性景观**: 列出2-3个该场景最显眼的特征。
- **感官细节**: 描述这里的独特声音和气味。

#### 3.3 生态与规则
- **控制势力/生物**: 谁主宰这里?主要居住着什么生物或NPC?
- **生存法则/特殊规则**: 进入者需要遵守的规则。
- **资源与产出**: 这里吸引主角的东西是什么?

#### 3.4 剧情与探索
- **核心功能**: 该场景在故事中的作用。
- **潜在危机/冲突点**: 这里可能发生的危机。
- **隐藏秘密/伏笔**: 埋藏一个关于世界观或主角身世的秘密。

### 4. 其他补充信息
- **进出条件**: 如何进入和离开?
- **时间流速**: 如有特殊,如洞天福地一天外界一年
- **场景演化**: 随着剧情发展,该场景可能发生的变化

---

# Input (用户输入)
【用户的提示信息】: {custom_prompt if custom_prompt else '无'}
"""
    
    return base_prompt
```

**新增API接口** (`backend/app/routers/ai.py`):

```python
@router.post(
    "/ai/scene-generator",
    summary="场景生成器",
    description="根据项目信息、世界观和用户提示,生成详细的场景设定"
)
def generate_scene(
    request_data: SceneGeneratorRequest,
    db: Session = Depends(get_db)
):
    """
    场景生成器
    
    根据项目信息、世界观设定和用户提示,生成详细的场景设定
    """
    try:
        # 调用服务生成场景
        scene = AIService.generate_scene(
            db=db,
            api_config_id=request_data.api_config_id,
            project_id=request_data.project_id,
            model_name=request_data.model_name or "gpt-3.5-turbo",
            custom_prompt=request_data.custom_prompt
        )
        
        # 构建响应
        response_data = SceneGeneratorResponse(scene=scene)
        
        return success_response(
            data=response_data,
            message="场景生成成功",
            code=200
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
```

**新增服务方法** (`backend/app/services/ai_service.py`):

```python
@staticmethod
def generate_scene(
    db: Session,
    api_config_id: int,
    project_id: int,
    model_name: str,
    custom_prompt: Optional[str] = None
) -> Dict[str, Any]:
    """
    生成场景
    
    Args:
        db: 数据库会话
        api_config_id: AI配置ID
        project_id: 项目ID
        model_name: 模型名称
        custom_prompt: 自定义提示词（用于指定具体要生成的场景描述或额外要求）
        
    Returns:
        Dict[str, Any]: 场景对象
        
    Raises:
        Exception: 生成失败时抛出异常
    """
    # 获取项目信息
    from app.services.project_service import ProjectService
    project = ProjectService.get_project_by_id(db, project_id)
    if not project:
        raise Exception("项目不存在")
    
    project_info = {
        'name': project.name,
        'theme': project.theme or '',
        'genre': project.genre or '',
        'description': project.description or ''
    }
    
    # 获取激活的世界观
    from app.services.worldview_service import WorldviewService
    from app.schemas.ai_chat_message import AIChatMessageQueryParams
    worldviews, _ = WorldviewService.get_worldviews_by_project(
        db,
        project_id,
        AIChatMessageQueryParams(page=1, page_size=1, sort_by="created_at", sort_order="desc")
    )
    worldview = worldviews[0] if worldviews else None
    worldview_dict = {
        'era_background': worldview.era_background if worldview else '',
        'geography': worldview.geography if worldview else '',
        'social_structure': worldview.social_structure if worldview else '',
        'internal_rules': worldview.internal_rules if worldview else ''
    }
    
    # 获取已有场景列表
    from app.services.scene_service import SceneService
    existing_scenes, _ = SceneService.get_scenes_by_project(
        db,
        project_id,
        AIChatMessageQueryParams(page=1, page_size=20, sort_by="created_at", sort_order="desc")
    )
    existing_scenes_list = [{'name': s.name, 'description': s.description} for s in existing_scenes]
    
    # 构建提示词
    from app.utils.prompt_builder import PromptBuilder
    prompt = PromptBuilder.build_scene_prompt(
        project, worldview, existing_scenes, custom_prompt
    )
    
    # 调用AI API
    content = AIService.call_ai_api(db, api_config_id, model_name, prompt)
    
    # 解析AI返回结果
    # 这里需要实现解析逻辑,将Markdown格式的场景描述转换为结构化数据
    scenes = AIService._parse_scene_response(content)
    
    return scenes[:count] if count > 0 else scenes

@staticmethod
def _parse_scene_response(content: str) -> List[Dict[str, Any]]:
    """
    解析场景生成器的响应
    
    Args:
        content: AI返回的原始内容
        
    Returns:
        List[Dict[str, Any]]: 解析后的场景列表
    """
    # 实现解析逻辑
    # 这里简化处理,实际需要根据Markdown格式进行详细解析
    scenes = []
    # TODO: 实现完整的解析逻辑
    return scenes
```

#### 3.2.3 服务端处理流程

1. 验证请求参数
2. 获取项目信息
3. 获取激活的世界观
4. 获取已有场景列表
5. 构建提示词(包括项目信息、世界观、已有场景、用户输入、自定义提示词)
6. 调用AI API
7. 解析AI返回结果
8. 记录AI调用记录
9. 返回生成的场景列表

---

### 3.3 AI调用记录功能

#### 3.3.1 功能描述
记录所有AI调用的详细信息,包括用户输入、AI响应、提示词、状态等,便于追溯和分析。

#### 3.3.2 实现方案

**新增Model** (`backend/app/models/ai_call_record.py`):

```python
"""
AI调用记录模型
用于记录所有AI调用的详细信息,包括用户输入、AI响应、提示词、状态等
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Index
from sqlalchemy.sql import func
from app.database import Base


class AICallRecord(Base):
    """
    AI调用记录模型
    
    用于记录所有AI调用的详细信息,包括用户输入、AI响应、提示词、状态等
    支持追溯和分析AI调用历史
    """
    
    __tablename__ = "ai_call_records"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="记录ID")
    
    # 关联信息
    api_config_id = Column(Integer, nullable=False, comment="使用的AI API配置ID")
    project_id = Column(Integer, comment="关联的项目ID（可选）")
    
    # 调用信息
    call_type = Column(String(50), nullable=False, comment="调用类型")
    model_name = Column(String(100), nullable=False, comment="使用的模型名称")
    
    # 输入输出
    user_input = Column(Text, comment="用户输入内容（原始消息或提示词）")
    ai_response_raw = Column(Text, comment="AI返回的原始响应内容")
    prompt_used = Column(Text, comment="实际使用的完整提示词")
    
    # 状态信息
    status = Column(String(20), nullable=False, comment="调用状态")
    error_message = Column(Text, comment="错误信息（如果失败）")
    
    # 统计信息
    prompt_tokens = Column(Integer, comment="提示词使用的token数量")
    completion_tokens = Column(Integer, comment="完成内容使用的token数量")
    total_tokens = Column(Integer, comment="总共使用的token数量")
    duration_ms = Column(Integer, comment="调用耗时（毫秒）")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    
    # 索引
    __table_args__ = (
        Index('idx_ai_call_records_api_config_id', 'api_config_id'),
        Index('idx_ai_call_records_project_id', 'project_id'),
        Index('idx_ai_call_records_call_type', 'call_type'),
        Index('idx_ai_call_records_created_at', 'created_at'),
        Index('idx_ai_call_records_status', 'status'),
        {'comment': 'AI调用记录表'}
    )
```

**新增Schema** (`backend/app/schemas/ai_call_record.py`):

```python
"""
AI调用记录相关的Pydantic模型
用于请求参数验证和响应数据序列化
"""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field


class AICallRecordResponse(BaseModel):
    """
    AI调用记录响应模型
    
    用于返回AI调用记录信息
    
    Attributes:
        id: 记录ID
        api_config_id: AI配置ID
        project_id: 项目ID
        call_type: 调用类型
        model_name: 模型名称
        user_input: 用户输入
        ai_response_raw: AI原始响应
        prompt_used: 使用的提示词
        status: 调用状态
        error_message: 错误信息
        prompt_tokens: 提示词使用的token数量
        completion_tokens: 完成内容使用的token数量
        total_tokens: 总共使用的token数量
        duration_ms: 调用耗时
        created_at: 创建时间
    """
    id: int = Field(..., description="记录ID")
    api_config_id: int = Field(..., description="AI配置ID")
    project_id: Optional[int] = Field(None, description="项目ID")
    call_type: str = Field(..., description="调用类型")
    model_name: str = Field(..., description="模型名称")
    user_input: Optional[str] = Field(None, description="用户输入")
    ai_response_raw: Optional[str] = Field(None, description="AI原始响应")
    prompt_used: Optional[str] = Field(None, description="使用的提示词")
            status: str = Field(..., description="调用状态")
            error_message: Optional[str] = Field(None, description="错误信息")
            prompt_tokens: Optional[int] = Field(None, description="提示词使用的token数量")
            completion_tokens: Optional[int] = Field(None, description="完成内容使用的token数量")
            total_tokens: Optional[int] = Field(None, description="总共使用的token数量")
            duration_ms: Optional[int] = Field(None, description="调用耗时")
            created_at: datetime = Field(..., description="创建时间")

class AICallRecordListResponse(BaseModel):
    """
    AI调用记录列表响应模型
    
    用于返回AI调用记录列表
    
    Attributes:
        items: 记录列表
        total: 总数
        page: 当前页
        page_size: 每页数量
        total_pages: 总页数
    """
    items: List[AICallRecordResponse] = Field(..., description="记录列表")
    total: int = Field(..., description="总数")
    page: int = Field(..., description="当前页")
    page_size: int = Field(..., description="每页数量")
    total_pages: int = Field(..., description="总页数")


class AICallRecordQueryParams(BaseModel):
    """
    AI调用记录查询参数模型
    
    用于查询AI调用记录
    
    Attributes:
        page: 页码
        page_size: 每页数量
        sort_by: 排序字段
        sort_order: 排序方向
        call_type: 调用类型过滤
        status: 状态过滤
        project_id: 项目ID过滤
        api_config_id: API配置ID过滤
    """
    page: int = Field(1, ge=1, description="页码")
    page_size: int = Field(20, ge=1, le=100, description="每页数量")
    sort_by: str = Field("created_at", description="排序字段")
    sort_order: str = Field("desc", regex="^(asc|desc)$", description="排序方向")
    call_type: Optional[str] = Field(None, description="调用类型过滤")
    status: Optional[str] = Field(None, description="状态过滤")
    project_id: Optional[int] = Field(None, description="项目ID过滤")
    api_config_id: Optional[int] = Field(None, description="API配置ID过滤")
```

**新增API接口** (`backend/app/routers/ai.py`):

```python
@router.get(
    "/ai/call-records",
    summary="获取AI调用记录列表",
    description="获取AI调用记录列表,支持分页、排序和过滤"
)
def get_ai_call_records(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量"),
    sort_by: str = Query("created_at", description="排序字段"),
    sort_order: str = Query("desc", regex="^(asc|desc)$", description="排序方向"),
    call_type: str = Query(None, description="调用类型过滤"),
    status: str = Query(None, description="状态过滤"),
    project_id: int = Query(None, description="项目ID过滤"),
    api_config_id: int = Query(None, description="API配置ID过滤"),
    db: Session = Depends(get_db)
):
    """获取AI调用记录列表"""
    query_params = AICallRecordQueryParams(
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order,
        call_type=call_type,
        status=status,
        project_id=project_id,
        api_config_id=api_config_id
    )

    records, total = AIService.get_ai_call_records(db, query_params)
    total_pages = (total + page_size - 1) // page_size

    # 将SQLAlchemy模型列表转换为Pydantic模型列表
    record_items = [AICallRecordResponse.model_validate(r) for r in records]

    list_response = AICallRecordListResponse(
        items=record_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

    return success_response(data=list_response, message="获取成功", code=200)


@router.get(
    "/ai/call-records/{record_id}",
    summary="获取AI调用记录详情",
    description="根据记录ID获取AI调用记录详情"
)
def get_ai_call_record(
    record_id: int,
    db: Session = Depends(get_db)
):
    """获取AI调用记录详情"""
    record = AIService.get_ai_call_record_by_id(db, record_id)
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")

    record_response = AICallRecordResponse.model_validate(record)
    return success_response(data=record_response, message="获取成功", code=200)
```

**新增服务方法** (`backend/app/services/ai_service.py`):

```python
@staticmethod
def create_ai_call_record(
    db: Session,
    api_config_id: int,
    call_type: str,
    model_name: str,
    user_input: Optional[str],
    ai_response_raw: Optional[str],
    prompt_used: str,
    status: str,
    error_message: Optional[str] = None,
    prompt_tokens: Optional[int] = None,
    completion_tokens: Optional[int] = None,
    total_tokens: Optional[int] = None,
    duration_ms: Optional[int] = None,
    project_id: Optional[int] = None
) -> AICallRecord:
    """
    创建AI调用记录
    
    Args:
        db: 数据库会话
        api_config_id: AI配置ID
        call_type: 调用类型
        model_name: 模型名称
        user_input: 用户输入
        ai_response_raw: AI原始响应
        prompt_used: 使用的提示词
        status: 调用状态
        error_message: 错误信息
        prompt_tokens: 提示词使用的token数量
        completion_tokens: 完成内容使用的token数量
        total_tokens: 总共使用的token数量
        duration_ms: 调用耗时
        project_id: 项目ID
        
    Returns:
        AICallRecord: 创建的记录对象
    """
    try:
        record = AICallRecord(
            api_config_id=api_config_id,
            project_id=project_id,
            call_type=call_type,
            model_name=model_name,
            user_input=user_input,
            ai_response_raw=ai_response_raw,
            prompt_used=prompt_used,
            status=status,
            error_message=error_message,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=total_tokens,
            duration_ms=duration_ms
        )
        
        db.add(record)
        db.commit()
        db.refresh(record)
        
        return record
    except Exception as e:
        db.rollback()
        raise Exception(f"创建AI调用记录失败: {str(e)}")

@staticmethod
def get_ai_call_record_by_id(db: Session, record_id: int) -> Optional[AICallRecord]:
    """根据ID获取AI调用记录"""
    return db.query(AICallRecord).filter(AICallRecord.id == record_id).first()

@staticmethod
def get_ai_call_records(db: Session, query_params: AICallRecordQueryParams) -> tuple[List[AICallRecord], int]:
    """获取AI调用记录列表"""
    query = db.query(AICallRecord)
    
    if query_params.call_type:
        query = query.filter(AICallRecord.call_type == query_params.call_type)
    
    if query_params.status:
        query = query.filter(AICallRecord.status == query_params.status)
    
    if query_params.project_id:
        query = query.filter(AICallRecord.project_id == query_params.project_id)
    
    if query_params.api_config_id:
        query = query.filter(AICallRecord.api_config_id == query_params.api_config_id)
    
    if query_params.sort_order == "desc":
        query = query.order_by(desc(getattr(AICallRecord, query_params.sort_by)))
    else:
        query = query.order_by(asc(getattr(AICallRecord, query_params.sort_by)))
    
    total = query.count()
    offset = (query_params.page - 1) * query_params.page_size
    records = query.offset(offset).limit(query_params.page_size).all()
    
    return records, total
```

#### 3.3.3 服务端处理流程

1. 在每次AI调用前,准备记录信息
2. 调用AI API并计时
3. 记录调用结果(成功或失败)
4. 保存到ai_call_records表
5. 提供查询接口,支持分页、排序、过滤

---

### 3.4 结构化输出功能

#### 3.4.1 功能描述
使用OpenAI的结构化输出功能,让AI返回符合数据库表结构的JSON数据,便于直接存储和使用。

#### 3.4.2 实现方案

**新增Pydantic模型** (`backend/app/schemas/ai_structured_output.py`):

```python
"""
AI结构化输出的Pydantic模型
用于定义AI返回的数据结构
"""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


# ==================== 世界观结构化输出 ====================

class WorldviewStructuredOutput(BaseModel):
    """
    世界观结构化输出模型
    
    用于定义世界观生成的结构化输出格式
    """
    era_background: str = Field(..., description="时代背景")
    geography: str = Field(..., description="地理环境")
    social_structure: str = Field(..., description="社会结构")
    culture_customs: str = Field(..., description="文化风俗")
    internal_rules: str = Field(..., description="内部逻辑规则")
    others: Optional[str] = Field(None, description="其他信息")


# ==================== 角色结构化输出 ====================

class CharacterRelationship(BaseModel):
    """
    角色关系模型
    """
    target: str = Field(..., description="关联对象姓名")
    relation: str = Field(..., description="关系类型")
    attitude: str = Field(..., description="当前态度")
    trend: str = Field(..., description="关系走向")
    dynamic: str = Field(..., description="互动模式简述")


class CharacterStructuredOutput(BaseModel):
    """
    角色结构化输出模型
    
    用于定义角色生成的结构化输出格式
    """
    name: str = Field(..., description="角色姓名")
    age: Optional[int] = Field(None, description="年龄")
    appearance: str = Field(..., description="外貌描述")
    personality: str = Field(..., description="性格特征")
    background_story: str = Field(..., description="故事背景")
    abilities: str = Field(..., description="能力描述")
    growth_arc: str = Field(..., description="成长弧线")
    relationships: List[CharacterRelationship] = Field(default_factory=list, description="人物关系")
    others: Optional[str] = Field(None, description="其他信息")


# ==================== 场景结构化输出 ====================

class SceneStructuredOutput(BaseModel):
    """
    场景结构化输出模型
    
    用于定义场景生成的结构化输出格式
    """
    name: str = Field(..., description="场景名称")
    scene_type: str = Field(..., description="场景类型")
    description: str = Field(..., description="场景描述")
    geography: Optional[str] = Field(None, description="地理信息")
    atmosphere: Optional[str] = Field(None, description="整体氛围")
    architecture: Optional[str] = Field(None, description="建筑风格")
    landmarks: Optional[str] = Field(None, description="标志性景观")
    ecology: Optional[str] = Field(None, description="生态与规则")
    resources: Optional[str] = Field(None, description="资源与产出")
    plot_function: Optional[str] = Field(None, description="剧情功能")
    crisis: Optional[str] = Field(None, description="潜在危机")
    secret: Optional[str] = Field(None, description="隐藏秘密")
    others: Optional[str] = Field(None, description="其他信息")
```

**修改AI服务方法** (`backend/app/services/ai_service.py`):

**重要说明**: 为了确保即使AI返回内容解析失败也能保存原始响应到调用记录中,我们采用 `create` + 手动解析的方式,而不是使用 `parse` 方法。

```python
@staticmethod
def get_response_format(model):
    """
    根据 Pydantic 模型生成 OpenAI 的 response_format 配置

    Args:
        model: Pydantic v2 模型类（如 WorldviewStructuredOutput）

    Returns:
        dict: 可直接用于 OpenAI API 的 response_format 参数

    Example:
        response_format = AIService.get_response_format(WorldviewStructuredOutput)
        client.chat.completions.create(..., response_format=response_format)
    """
    from pydantic import BaseModel

    if not issubclass(model, BaseModel):
        raise TypeError("model 必须是 pydantic.BaseModel 的子类")

    schema_name = model.__name__

    return {
        "type": "json_schema",
        "json_schema": {
            "name": schema_name,
            "schema": model.model_json_schema(),
            "strict": True,
        }
    }

@staticmethod
def call_ai_api_structured(
    db: Session,
    api_config_id: int,
    model_name: str,
    prompt: str,
    response_format: BaseModel,
    call_type: str = "chat",
    project_id: Optional[int] = None
):
    """
    调用AI API生成结构化输出内容（带调用记录）
    使用 create + 手动解析的方式，即使解析失败也能保存原始响应

    Args:
        db: 数据库会话
        api_config_id: AI配置ID
        model_name: 模型名称
        prompt: 提示词
        response_format: 响应格式（Pydantic模型）
        call_type: 调用类型
        project_id: 项目ID

    Returns:
        解析后的结构化数据

    Raises:
        Exception: API调用失败时抛出异常
    """
    import time
    import json
    from pydantic import ValidationError

    # 记录开始时间
    start_time = time.time()

    # 获取API配置
    config = AIService.get_ai_config_by_id(db, api_config_id)
    if not config:
        raise Exception("AI配置不存在")

    # 初始化记录变量
    ai_response_raw = None
    status = "success"
    error_message = None
    prompt_tokens = None
    completion_tokens = None
    total_tokens = None

    # 使用OpenAI库调用API
    try:
        from openai import OpenAI

        # 创建OpenAI客户端
        client = OpenAI(
            api_key=config.api_key,
            base_url=config.api_url
        )

        # 生成 response_format 配置
        response_format_config = AIService.get_response_format(response_format)

        # 调用API（使用 create + 手动解析）
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            response_format=response_format_config
        )

        # 获取模型返回的原始内容
        content_origin = response.choices[0].message.content
        ai_response_raw = content_origin

        # 获取token使用情况
        if hasattr(response, 'usage') and response.usage:
            prompt_tokens = response.usage.prompt_tokens
            completion_tokens = response.usage.completion_tokens
            total_tokens = response.usage.total_tokens

        # 手动解析JSON内容
        try:
            parsed_data = json.loads(content_origin)
            parsed_content = response_format.model_validate(parsed_data)
            return parsed_content
        except (json.JSONDecodeError, ValidationError) as e:
            # 解析失败，但原始内容已保存
            status = "success"  # API调用成功，只是解析失败
            error_message = f"解析失败: {str(e)}"
            # 抛出异常，让调用方知道解析失败了
            raise Exception(f"AI返回内容解析失败: {str(e)}")

    except Exception as e:
        # 区分是API调用失败还是解析失败
        if ai_response_raw is None:
            # API调用失败
            status = "failed"
            error_message = str(e)
            raise Exception(f"AI API调用失败: {str(e)}")
        else:
            # 解析失败，已经在上面处理了
            raise
    finally:
        # 计算耗时
        duration_ms = int((time.time() - start_time) * 1000)

        # 记录AI调用
        try:
            AIService.create_ai_call_record(
                db=db,
                api_config_id=api_config_id,
                project_id=project_id,
                call_type=call_type,
                model_name=model_name,
                ai_response_raw=ai_response_raw,
                prompt_used=prompt,
                status=status,
                error_message=error_message,
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=total_tokens,
                duration_ms=duration_ms
            )
        except Exception as record_error:
            # 记录失败不影响主流程
            print(f"记录AI调用失败: {str(record_error)}")
```

**关键改进点**:
1. 使用 `client.chat.completions.create` 替代 `client.chat.completions.parse`
2. 先获取原始响应内容 `content_origin`
3. 使用 `json.loads` 和 `model_validate` 手动解析
4. 即使解析失败，原始响应也会被保存到 `ai_call_records` 表
5. 通过 `status` 和 `error_message` 字段区分API调用失败和解析失败

**修改世界观生成方法** (`backend/app/services/ai_service.py`):

```python
@staticmethod
def generate_worldview(
    db: Session,
    api_config_id: int,
    project_id: int,
    model_name: str,
    custom_prompt: Optional[str] = None
) -> Dict[str, str]:
    """
    生成世界观(使用结构化输出)
    
    Args:
        db: 数据库会话
        api_config_id: AI配置ID
        project_id: 项目ID
        model_name: 模型名称
        custom_prompt: 自定义提示词
        
    Returns:
        Dict[str, str]: 世界观信息
        
    Raises:
        Exception: 生成失败时抛出异常
    """
    # 获取项目信息
    from app.services.project_service import ProjectService
    project = ProjectService.get_project_by_id(db, project_id)
    if not project:
        raise Exception("项目不存在")
    
    project_info = {
        'name': project.name,
        'theme': project.theme or '',
        'genre': project.genre or '',
        'description': project.description or ''
    }
    
    # 构建提示词
    from app.utils.prompt_builder import PromptBuilder
    prompt = PromptBuilder.build_worldview_prompt(project_info, custom_prompt)
    
    # 调用AI API(使用结构化输出)
    from app.schemas.ai_structured_output import WorldviewStructuredOutput
    parsed_content, response_info = AIService.call_ai_api_structured(
        db=db,
        api_config_id=api_config_id,
        model_name=model_name,
        prompt=prompt,
        response_format=WorldviewStructuredOutput,
        project_id=project_id
    )
    
    # 转换为字典
    worldview = parsed_content.model_dump()
    
    # 记录AI调用
    AIService.create_ai_call_record(
        db=db,
        api_config_id=api_config_id,
        call_type="worldview",
        model_name=model_name,
        user_input=project.description,
        ai_response_raw=response_info.get('raw_content'),
        prompt_used=prompt,
        status="success",
        prompt_tokens=response_info.get('prompt_tokens'),
        completion_tokens=response_info.get('completion_tokens'),
        total_tokens=response_info.get('total_tokens'),
        duration_ms=response_info.get('duration_ms'),
        project_id=project_id
    )
    
    return worldview
```

**修改角色生成方法** (`backend/app/services/ai_service.py`):

```python
@staticmethod
def generate_character(
    db: Session,
    api_config_id: int,
    project_id: int,
    character_type: str,
    model_name: str,
    custom_prompt: Optional[str] = None
) -> Dict[str, Any]:
    """
    生成角色(使用结构化输出)
    
    Args:
        db: 数据库会话
        api_config_id: AI配置ID
        project_id: 项目ID
        character_type: 角色类型
        model_name: 模型名称
        custom_prompt: 自定义提示词
        
    Returns:
        Dict[str, Any]: 角色信息
        
    Raises:
        Exception: 生成失败时抛出异常
    """
    # 获取项目信息
    from app.services.project_service import ProjectService
    project = ProjectService.get_project_by_id(db, project_id)
    if not project:
        raise Exception("项目不存在")
    
    project_info = {
        'name': project.name,
        'theme': project.theme or '',
        'genre': project.genre or ''
    }
    
    # 获取激活的世界观(修复bug:查询当前激活的世界观)
    from app.services.worldview_service import WorldviewService
    worldview = WorldviewService.get_active_worldview(db, project_id)
    if not worldview:
        raise Exception("项目没有激活的世界观,请先创建并激活世界观")
    
    worldview_dict = {
        'era_background': worldview.era_background or '',
        'social_structure': worldview.social_structure or '',
        'internal_rules': worldview.internal_rules or '',
        'geography': worldview.geography or '',
        'culture_customs': worldview.culture_customs or ''
    }
    
    # 构建提示词(修复bug:将角色类型添加到提示词中)
    from app.utils.prompt_builder import PromptBuilder
    prompt = PromptBuilder.build_character_prompt(
        project_info, worldview_dict, character_type, custom_prompt
    )
    
    # 调用AI API(使用结构化输出)
    from app.schemas.ai_structured_output import CharacterStructuredOutput
    parsed_content, response_info = AIService.call_ai_api_structured(
        db=db,
        api_config_id=api_config_id,
        model_name=model_name,
        prompt=prompt,
        response_format=CharacterStructuredOutput,
        project_id=project_id
    )
    
    # 转换为字典
    character = parsed_content.model_dump()
    
    # 记录AI调用
    AIService.create_ai_call_record(
        db=db,
        api_config_id=api_config_id,
        call_type="character",
        model_name=model_name,
        user_input=f"角色类型: {character_type}",
        ai_response_raw=response_info.get('raw_content'),
        prompt_used=prompt,
        status="success",
        prompt_tokens=response_info.get('prompt_tokens'),
        completion_tokens=response_info.get('completion_tokens'),
        total_tokens=response_info.get('total_tokens'),
        duration_ms=response_info.get('duration_ms'),
        project_id=project_id
    )
    
    return character
```

#### 3.4.3 服务端处理流程

1. 构建提示词
2. 调用AI API,使用response_format参数指定结构化输出格式
3. 解析返回的结构化数据
4. 记录AI调用(包括原始响应)
5. 返回结构化数据

---

### 3.5 细纲生成功能增强

#### 3.5.1 功能描述
细纲生成不再强制绑定章节序号,支持一次性生成多个章节的细纲。

#### 3.5.2 实现方案

**修改Schema** (`backend/app/schemas/ai_generator.py`):

```python
class DetailedOutlineGeneratorRequest(BaseModel):
    """
    细纲生成器请求模型

    用于验证细纲生成器的请求参数

    Attributes:
        api_config_id: AI配置ID,必填
        project_id: 项目ID,必填
        chapter_count: 需要生成的章节数量,可选
        model_name: 模型名称,可选
        custom_prompt: 自定义提示词,可选
    """
    model_config = ConfigDict(protected_namespaces=())

    api_config_id: int = Field(..., description="AI配置ID")
    project_id: int = Field(..., description="项目ID")
    chapter_count: Optional[int] = Field(None, ge=1, le=50, description="需要生成的章节数量（可选）")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")
    # 注意：系统会自动获取项目激活的大纲，无需手动传入outline_id
```

**修改PromptBuilder方法** (`backend/app/utils/prompt_builder.py`):

```python
@staticmethod
def build_detailed_outline_prompt(
    project_info: dict,
    worldview: dict,
    characters: list,
    outline: Optional[str],
    chapter_count: Optional[int],
    start_chapter: Optional[int],
    custom_prompt: Optional[str] = None
) -> str:
    """
    构建细纲生成器的提示词
    
    Args:
        project_info: 项目信息字典
        worldview: 世界观信息字典
        characters: 角色信息列表
        outline: 大纲内容
        chapter_count: 章节数量
        start_chapter: 起始章节序号
        custom_prompt: 自定义提示词
        
    Returns:
        str: 构建好的提示词
    """
    # 构建章节范围描述
    if chapter_count:
        if start_chapter:
            chapter_range = f"第{start_chapter}章到第{start_chapter + chapter_count - 1}章(共{chapter_count}章)"
        else:
            chapter_range = f"共{chapter_count}章"
    else:
        chapter_range = "根据大纲确定"
    
    # 基础提示词
    base_prompt = f"""# Role (角色设定)
你是一位深谙网文连载节奏、擅长将宏观蓝图拆解为可执行方案的金牌细纲师。你能够精准把控每一章的"起承转合",确保剧情紧凑、爽点密集,同时巧妙调度已有角色与场景,埋设伏笔。

# Context (背景信息)
请全面阅读以下小说的基础设定及总体规划,这是我们生成细纲的依据:
- **小说名称**: {project_info.get('name', '未命名')}
- **主题设定**: {project_info.get('theme', '未指定')}
- **小说类型**: {project_info.get('genre', '未指定')}
- **灵感详情描述**: {project_info.get('description', '未指定')}
- **世界观设定**: {worldview.get('era_background', '')}
- **总体大纲**: {outline if outline else '无'}

# Task (任务)
请根据【用户的提示信息】,生成{chapter_range}的详细细纲。
**注意**:
- 如果提示信息指定了范围,则严格按该范围生成。
- 如果提示信息为空,默认生成前10-15章。

# Constraints (创作约束)
1.  **人物一致性**: 角色行为必须符合人设,体现人物成长。
2.  **节奏控制**: 每章预估字数2000-3000字。
    - **开篇(约300-500字)**: 承接上章,切入冲突或场景。
    - **发展(约1000-1500字)**: 剧情推进,铺垫或交锋。
    - **高潮/转折(约500-800字)**: 本章最精彩的爽点或核心冲突爆发。
    - **结尾钩子(约200-300字)**: 留下悬念,诱导点击下一章。
3.  **功能明确**: 每章必须有单一核心功能(如:金手指升级、打脸反派、获得线索、感情升温)。

# Output Structure (输出结构)
请严格按照以下Markdown格式输出细纲:

## [范围标题] 细纲拆解

### 本卷/阶段总览
- **涵盖章节**: 第X章 - 第Y章
- **本卷核心目标**: [一句话概括]
- **本卷伏笔规划**:
    - **埋设**: [列出本卷要埋的新伏笔]
    - **回收**: [列出本卷要回收的前文伏笔]

---

### 第X章: [章节标题]
- **章节序号**: 第X章
- **核心功能**: [如:退婚打脸 / 金手指觉醒 / 探索新地图]

#### 1. 剧情节奏拆解
- **【开篇】承接与切入**:
  - [描述开篇场景,主角当前状态,如何快速吸引读者]
- **【发展】冲突与铺垫**:
  - [事件A:发生了什么?对手的挑衅或新的机遇]
  - [事件B:主角如何应对?展示了什么能力或心态?]
- **【高潮】爽点/爆发**:
  - [本章最关键的情节:打脸成功、获得宝物、真相揭露等]
- **【结尾】悬念钩子**:
  - [结尾发生了什么意外?或者引出了什么新危机?]

#### 2. 细节补充
- **伏笔/暗线**: [本章是否埋设了线索?]
- **人物推进**: [本章主角/配角的认知、情感或实力发生了什么微小变化?]
- **爽点设计**: [简要说明爽点类型]

---

# Input (用户输入)
【用户的提示信息】: 请生成{chapter_range}的细纲
"""
    
    # 如果有自定义提示词,追加到基础提示词后
    if custom_prompt:
        base_prompt += f"\n\n# Custom Requirements (自定义要求)\n{custom_prompt}"
    
    return base_prompt
```

#### 3.5.3 服务端处理流程

1. 验证请求参数
2. 获取项目信息、世界观、角色、大纲
3. 构建提示词(支持指定章节范围)
4. 调用AI API
5. 解析返回的细纲(可能包含多个章节)
6. 为每个章节创建detailed_outline记录(chapter_number可选)
7. 记录AI调用
8. 返回生成的细纲列表

---

### 3.6 章节生成功能增强

#### 3.6.1 功能描述
章节生成支持增加前面3-5章的内容,以及后面3-5章的细纲作为提示词。

#### 3.6.2 实现方案

**修改Schema** (`backend/app/schemas/ai_generator.py`):

```python
class ChapterGeneratorRequest(BaseModel):
    """
    章节生成器请求模型
    
    用于验证章节生成器的请求参数
    
    Attributes:
        api_config_id: AI配置ID,必填
        project_id: 项目ID,必填
        chapter_number: 章节序号,必填
        context_chapter_count: 需要包含的前几章数量,可选,默认为3
        future_outline_count: 需要包含的后续细纲数量,可选,默认为3
        model_name: 模型名称,可选
        custom_prompt: 自定义提示词,可选
    """
    model_config = ConfigDict(protected_namespaces=())
    
    api_config_id: int = Field(..., description="AI配置ID")
    project_id: int = Field(..., description="项目ID")
    chapter_number: int = Field(..., ge=1, description="章节序号")
    context_chapter_count: int = Field(3, ge=0, le=10, description="需要包含的前几章数量")
    future_outline_count: int = Field(3, ge=0, le=10, description="需要包含的后续细纲数量")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")
```

**修改PromptBuilder方法** (`backend/app/utils/prompt_builder.py`):

```python
@staticmethod
def build_chapter_prompt(
    project_info: dict,
    worldview: dict,
    characters: list,
    detailed_outline: str,
    previous_chapters: str,
    future_outlines: str,
    custom_prompt: Optional[str] = None
) -> str:
    """
    构建章节生成器的提示词
    
    Args:
        project_info: 项目信息字典
        worldview: 世界观信息字典
        characters: 角色信息列表
        detailed_outline: 细纲内容
        previous_chapters: 前几章的内容
        future_outlines: 后续细纲
        custom_prompt: 自定义提示词
        
    Returns:
        str: 构建好的提示词
    """
    # 构建上下文
    context = ""
    if previous_chapters:
        context += f"\n\n## 2. 剧情记忆 (前文回顾)\n### 更早章节摘要\n{previous_chapters}"
    
    if future_outlines:
        context += f"\n\n## 3. 剧情规划 (后续走向)\n### 后续细纲规划\n{future_outlines}"
    
    # 基础提示词
    base_prompt = f"""# Role (角色设定)
你是一位文笔老练、深谙网文连载节奏的资深作家。你拥有极强的文本连贯性把控能力,能够根据既定的细纲框架,输出画面感强、人物性格鲜明、完全符合世界观的正文内容。你擅长使用"Show, Don't Tell"的技巧,通过动作、神态和环境描写来推动故事。

# Context (背景信息库)
在开始创作前,请务必加载并仔细阅读以下所有信息:

## 1. 核心设定 (世界观与角色库)
- **小说名称**: {project_info.get('name', '未命名')}
- **类型与主题**: {project_info.get('genre', '未指定')}、{project_info.get('theme', '未指定')}
- **世界观摘要**: {worldview.get('era_background', '')} (请重点关注本章涉及的环境规则、力量体系)
{context}

## 4. 剧情规划 (创作路标)
### 本章细纲
{detailed_outline}

# Task (任务)
请根据【用户的提示信息】,结合上述背景和细纲,撰写**紧接在"近期章节摘要"之后的那一章**的完整正文。

# Constraints (创作约束)
1.  **无缝衔接**: 开篇第一段必须自然承接上一章的结尾(或情绪),确保时间和空间的连续性,不要生硬地开启新场景,除非细纲明确要求场景切换。
2.  **严格遵循细纲**: 本章的核心剧情节点、冲突爆发、伏笔埋设必须与细纲完全一致。**严禁**将后续几章的剧情在本章写完(如:不要在细纲要求只是"获得线索"时就直接写"击败了最终BOSS")。
3.  **符合人设与设定**: 角色的言行举止必须严格符合人设描述;能力使用和场景描写必须符合世界观,杜绝OOC(角色崩坏)和战力崩坏。
4.  **描写细腻 (Show, Don't Tell)**:
    - 多用感官描写(视觉、听觉、嗅觉)营造氛围。
    - 打斗场面要写出动作的连贯性和打击感。
    - 对话要简练且符合人物身份,避免长篇大论的说明性文字。
5.  **节奏与字数**: 正文内容控制在2000-3000字左右(根据用户要求调整)。节奏要紧凑,避免注水,每一段描写都要为剧情或人物服务。
6.  **结尾悬念**: 章节结束时,必须在细纲规划的节点停下,并留下一个钩子(悬念、危机或期待),吸引读者点击下一章。

# Output Structure (输出结构)
请直接输出小说正文,**不要**包含任何结构化标记(如"【开篇】"、"【高潮】"等),不要包含任何解释性文字。

格式如下:

# 第[章节序号]章 [章节标题]

[正文内容...]
"""
    
    # 如果有自定义提示词,追加到基础提示词后
    if custom_prompt:
        base_prompt += f"\n\n# Custom Requirements (自定义要求)\n{custom_prompt}"
    
    return base_prompt
```

**修改章节生成方法** (`backend/app/services/ai_service.py`):

```python
@staticmethod
def generate_chapter(
    db: Session,
    api_config_id: int,
    project_id: int,
    detailed_outline_id: int,
    context_chapter_count: int,
    future_outline_count: int,
    model_name: str,
    custom_prompt: Optional[str] = None
) -> Dict[str, str]:
    """
    生成章节
    
    Args:
        db: 数据库会话
        api_config_id: AI配置ID
        project_id: 项目ID
        detailed_outline_id: 细纲ID
        context_chapter_count: 前几章数量
        future_outline_count: 后续细纲数量
        model_name: 模型名称
        custom_prompt: 自定义提示词
        
    Returns:
        Dict[str, str]: 章节信息
        
    Raises:
        Exception: 生成失败时抛出异常
    """
    # 获取项目信息
    from app.services.project_service import ProjectService
    project = ProjectService.get_project_by_id(db, project_id)
    if not project:
        raise Exception("项目不存在")
    
    project_info = {
        'name': project.name,
        'genre': project.genre or ''
    }
    
    # 获取激活的世界观
    from app.services.worldview_service import WorldviewService
    worldview = WorldviewService.get_active_worldview(db, project_id)
    worldview_dict = {
        'era_background': worldview.era_background if worldview else '',
        'internal_rules': worldview.internal_rules if worldview else ''
    }
    
    # 获取细纲信息
    from app.services.detailed_outline_service import DetailedOutlineService
    detailed_outline = DetailedOutlineService.get_detailed_outline_by_id(db, detailed_outline_id)
    if not detailed_outline:
        raise Exception("细纲不存在")
    
    detailed_outline_content = detailed_outline.content or ''
    
    # 获取前几章内容作为上下文
    from app.services.chapter_service import ChapterService
    from app.schemas.chapter import ChapterQueryParams
    previous_content = ''
    if context_chapter_count > 0:
        previous_chapters, _ = ChapterService.get_chapters_by_project(
            db,
            project_id,
            ChapterQueryParams(page=1, page_size=context_chapter_count, sort_by="chapter_number", sort_order="desc")
        )
        for i, chapter in enumerate(previous_chapters[-context_chapter_count:] if context_chapter_count > 0 else []):
            if chapter.content:
                previous_content += f"\n\n第{chapter.chapter_number}章：{chapter.title}\n{chapter.content}"
    
    # 获取后续细纲
    future_outlines = ''
    if future_outline_count > 0 and detailed_outline.chapter_number:
        future_outlines_list, _ = DetailedOutlineService.get_detailed_outlines_by_project(
            db,
            project_id,
            ChapterQueryParams(page=1, page_size=future_outline_count, sort_by="chapter_number", sort_order="asc")
        )
        # 找到当前细纲之后的细纲
        found_current = False
        for outline in future_outlines_list:
            if outline.id == detailed_outline_id:
                found_current = True
                continue
            if found_current and outline.content:
                future_outlines += f"\n\n第{outline.chapter_number or 'N'}章细纲:\n{outline.content}"
    
    # 构建提示词
    from app.utils.prompt_builder import PromptBuilder
    prompt = PromptBuilder.build_chapter_prompt(
        project_info, worldview_dict, [], detailed_outline_content, previous_content, future_outlines, custom_prompt
    )
    
    # 调用AI API
    content = AIService.call_ai_api(db, api_config_id, model_name, prompt)
    
    # 解析章节标题和内容
    lines = content.split('\n')
    title = f"第{detailed_outline.chapter_number}章" if detailed_outline.chapter_number else "新章节"
    chapter_content = content
    
    # 尝试提取标题
    for line in lines[:5]:
        if '第' in line and '章' in line and '：' in line:
            title = line.strip()
            break
    
    # 记录AI调用
    AIService.create_ai_call_record(
        db=db,
        api_config_id=api_config_id,
        call_type="chapter",
        model_name=model_name,
        user_input=f"细纲ID: {detailed_outline_id}",
        ai_response_raw=content,
        prompt_used=prompt,
        status="success",
        prompt_tokens=None,
        completion_tokens=None,
        total_tokens=None,
        duration_ms=None,
        project_id=project_id
    )
    
    return {
        'chapter_number': detailed_outline.chapter_number,
        'title': title,
        'content': chapter_content
    }
```

#### 3.6.3 服务端处理流程

1. 验证请求参数
2. 获取项目信息、世界观
3. 获取当前细纲
4. 获取前几章内容(根据context_chapter_count)
5. 获取后续细纲(根据future_outline_count)
6. 构建提示词(包含前文回顾和后续规划)
7. 调用AI API
8. 解析章节标题和内容
9. 记录AI调用
10. 返回生成的章节信息

---

## 4. Bug修复详细设计

### 4.1 AI普通对话功能500错误修复

#### 4.1.1 问题分析
查看`backend/app/routers/ai.py`中的`send_message`函数,发现可能的问题:
1. 历史消息查询可能返回空列表
2. API调用失败时未正确处理异常
3. 响应解析可能出错

#### 4.1.2 修复方案

**修改send_message函数** (`backend/app/routers/ai.py`):

```python
@router.post(
    "/ai/chat-sessions/{session_id}/messages",
    summary="发送消息",
    description="向指定对话会话发送消息,支持多轮对话"
)
def send_message(
    session_id: int,
    message_data: AIChatMessageCreate,
    db: Session = Depends(get_db)
):
    """
    发送消息
    """
    import logging
    import time
    from datetime import datetime

    # 配置日志
    logger = logging.getLogger(__name__)

    try:
        # 记录开始时间
        start_time = time.time()

        # 保存用户消息
        logger.info(f"[Session {session_id}] 开始处理用户消息")
        user_message = AIService.create_chat_message(db, session_id, message_data)
        logger.info(f"[Session {session_id}] 用户消息已保存,消息ID: {user_message.id}")

        # 获取对话会话信息
        session = AIService.get_chat_session_by_id(db, session_id)
        if not session:
            logger.error(f"[Session {session_id}] 会话不存在")
            raise HTTPException(status_code=404, detail="会话不存在")
        logger.info(f"[Session {session_id}] 会话信息获取成功,API配置ID: {session.api_config_id}")

        # 获取API配置
        api_config = AIService.get_ai_config_by_id(db, session.api_config_id)
        if not api_config:
            logger.error(f"[Session {session_id}] API配置不存在,配置ID: {session.api_config_id}")
            raise HTTPException(status_code=404, detail="API配置不存在")
        logger.info(f"[Session {session_id}] API配置获取成功,服务商: {api_config.provider_name}")

        # 获取对话历史(用于上下文)
        messages, _ = AIService.get_chat_messages_by_session(
            db,
            session_id,
            AIChatMessageQueryParams(page=1, page_size=100, sort_by="created_at", sort_order="asc")
        )
        logger.info(f"[Session {session_id}] 获取到 {len(messages)} 条历史消息")

        # 构建消息历史
        chat_history = []
        if session.template_id:
            # 获取模板的系统提示词
            template = AIService.get_chat_template_by_id(db, session.template_id)
            if template and template.system_prompt:
                chat_history.append({
                    "role": "system",
                    "content": template.system_prompt
                })
                logger.info(f"[Session {session_id}] 已添加系统提示词,模板ID: {session.template_id}")

        # 添加历史消息(排除刚保存的用户消息,避免重复)
        for msg in messages:
            if msg.id != user_message.id:  # 排除刚保存的用户消息
                chat_history.append({
                    "role": msg.role,
                    "content": msg.content
                })

        # 添加当前用户消息
        chat_history.append({
            "role": "user",
            "content": message_data.content
        })

        # 调用OpenAI API
        logger.info(f"[Session {session_id}] 准备调用OpenAI API")
        logger.info(f"[Session {session_id}] 请求参数 - 模型: {message_data.model_name}, 消息数: {len(chat_history)}, 温度: 0.7")
        logger.info(f"[Session {session_id}] API URL: {api_config.api_url}")

        try:
            from openai import OpenAI

            client = OpenAI(
                api_key=api_config.api_key,
                base_url=api_config.api_url
            )

            logger.info(f"[Session {session_id}] 开始发送请求到OpenAI API...")
            response = client.chat.completions.create(
                model=message_data.model_name,
                messages=chat_history,
                temperature=0.7
            )
            logger.info(f"[Session {session_id}] OpenAI API调用成功")

            # 检查响应是否包含choices
            if not hasattr(response, 'choices') or response.choices is None:
                logger.error(f"[Session {session_id}] API响应中缺少choices字段")
                raise HTTPException(
                    status_code=500,
                    detail=f"AI API返回了无效的响应:响应中缺少choices字段"
                )

            if len(response.choices) == 0:
                logger.error(f"[Session {session_id}] API响应中的choices为空列表")
                raise HTTPException(
                    status_code=500,
                    detail=f"AI API返回了无效的响应:choices为空列表"
                )

            logger.info(f"[Session {session_id}] API返回了 {len(response.choices)} 个选择")
            logger.info(f"[Session {session_id}] 第一个选择的finish_reason: {response.choices[0].finish_reason}")

            # 获取AI回复内容
            if not hasattr(response.choices[0], 'message'):
                logger.error(f"[Session {session_id}] API响应中的choice缺少message字段")
                raise HTTPException(
                    status_code=500,
                    detail=f"AI API返回了无效的响应:choice中缺少message字段"
                )

            ai_content = response.choices[0].message.content
            if ai_content is None:
                logger.warning(f"[Session {session_id}] AI返回的内容为None")
                ai_content = ""

            logger.info(f"[Session {session_id}] AI回复内容长度: {len(ai_content)} 字符")

            # 计算耗时
            duration_ms = int((time.time() - start_time) * 1000)

            # 提取token使用情况
            prompt_tokens = response.usage.prompt_tokens if hasattr(response, 'usage') and response.usage else None
            completion_tokens = response.usage.completion_tokens if hasattr(response, 'usage') and response.usage else None
            total_tokens = response.usage.total_tokens if hasattr(response, 'usage') and response.usage else None

            # 构建提示词(用于记录)
            prompt_used = ""
            for msg in chat_history:
                prompt_used += f"[{msg['role']}]: {msg['content']}\n"

            # 记录AI调用
            AIService.create_ai_call_record(
                db=db,
                api_config_id=api_config.id,
                call_type="chat",
                model_name=message_data.model_name,
                user_input=message_data.content,
                ai_response_raw=ai_content,
                prompt_used=prompt_used,
                status="success",
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=total_tokens,
                duration_ms=duration_ms,
                project_id=None  # 普通对话可能没有项目
            )

        except HTTPException:
            # 记录失败的AI调用
            duration_ms = int((time.time() - start_time) * 1000)
            AIService.create_ai_call_record(
                db=db,
                api_config_id=api_config.id,
                call_type="chat",
                model_name=message_data.model_name,
                user_input=message_data.content,
                ai_response_raw=None,
                prompt_used=prompt_used if 'prompt_used' in locals() else '',
                status="failed",
                error_message=str(e),
                prompt_tokens=None,
                completion_tokens=None,
                total_tokens=None,
                duration_ms=duration_ms,
                project_id=None
            )
            raise
        except Exception as api_error:
            logger.error(f"[Session {session_id}] OpenAI API调用失败: {str(api_error)}")
            import traceback
            logger.error(f"[Session {session_id}] API错误堆栈: {traceback.format_exc()}")
            
            # 记录失败的AI调用
            duration_ms = int((time.time() - start_time) * 1000)
            AIService.create_ai_call_record(
                db=db,
                api_config_id=api_config.id,
                call_type="chat",
                model_name=message_data.model_name,
                user_input=message_data.content,
                ai_response_raw=None,
                prompt_used=prompt_used if 'prompt_used' in locals() else '',
                status="failed",
                error_message=str(api_error),
                prompt_tokens=None,
                completion_tokens=None,
                total_tokens=None,
                duration_ms=duration_ms,
                project_id=None
            )
            
            raise HTTPException(
                status_code=500,
                detail=f"AI API调用失败: {str(api_error)}"
            )

        # 保存AI回复
        logger.info(f"[Session {session_id}] 准备保存AI回复")
        ai_message_data = AIChatMessageCreate(
            role="assistant",
            content=ai_content
        )
        ai_message = AIService.create_chat_message(db, session_id, ai_message_data)
        logger.info(f"[Session {session_id}] AI回复已保存,消息ID: {ai_message.id}")

        ai_message_response = AIChatMessageResponse.model_validate(ai_message)
        logger.info(f"[Session {session_id}] 消息处理完成")

        return Response(
            content=success_response(data=ai_message_response, message="消息发送成功", code=201).model_dump_json(),
            status_code=201,
            media_type="application/json"
        )
    except HTTPException:
        raise
    except Exception as e:
        import traceback
        logger.error(f"[Session {session_id}] 处理消息时发生未预期的错误: {str(e)}")
        logger.error(f"[Session {session_id}] 错误堆栈: {traceback.format_exc()}")
        error_detail = f"{str(e)}\n{traceback.format_exc()}"
        raise HTTPException(status_code=400, detail=error_detail)
```

#### 4.1.3 修复要点

1. 修复历史消息重复问题:排除刚保存的用户消息
2. 添加完整的错误处理和日志记录
3. 记录AI调用(成功和失败)
4. 添加token统计和耗时统计

---

### 4.2 创建角色bug修复

#### 4.2.1 问题分析
查看`backend/app/services/ai_service.py`中的`generate_character`方法,发现以下问题:
1. 获取世界观时没有查询当前激活的世界观,而是获取最新的
2. 角色类型(character_type)没有实际使用到prompt中

#### 4.2.2 修复方案

**修改WorldviewService** (`backend/app/services/worldview_service.py`):

```python
@staticmethod
def get_active_worldview(db: Session, project_id: int) -> Optional[Worldview]:
    """
    获取项目激活的世界观
    
    Args:
        db: 数据库会话
        project_id: 项目ID
        
    Returns:
        Optional[Worldview]: 激活的世界观,不存在则返回None
    """
    return db.query(Worldview).filter(
        Worldview.project_id == project_id,
        Worldview.is_active == True,
        Worldview.deleted_at.is_(None)
    ).first()
```

**修改PromptBuilder** (`backend/app/utils/prompt_builder.py`):

```python
@staticmethod
def build_character_prompt(
    project_info: dict,
    worldview: dict,
    character_type: str,
    custom_prompt: Optional[str] = None
) -> str:
    """
    构建角色生成器的提示词
    
    Args:
        project_info: 项目信息字典
        worldview: 世界观信息字典
        character_type: 角色类型
        custom_prompt: 自定义提示词
        
    Returns:
        str: 构建好的提示词
    """
    # 角色类型映射
    type_mapping = {
        'protagonist': '主角',
        'antagonist': '反派',
        'supporting': '配角',
        'mentor': '导师',
        'friend': '朋友',
        'enemy': '敌人'
    }
    
    type_name = type_mapping.get(character_type, character_type)
    
    # 基础提示词
    base_prompt = f"""# Role (角色设定)
你是一位深谙人性、擅长为长篇网文塑造灵魂人物的金牌角色设计师。你懂得如何通过"性格缺陷"、"核心欲望"和"成长弧线"来让读者对角色产生强烈的共情或仇恨。

# Context (背景信息)
请仔细阅读以下长篇小说的基础设定,这将是我们设计角色的基石:
- **小说名称**: {project_info.get('name', '未命名')}
- **主题设定**: {project_info.get('theme', '未指定')}
- **小说类型**: {project_info.get('genre', '未指定')}
- **灵感详情描述**: {project_info.get('description', '未指定')}
- **世界观设定**:
  - 时代背景: {worldview.get('era_background', '')}
  - 地理环境: {worldview.get('geography', '')}
  - 社会结构: {worldview.get('social_structure', '')}
  - 内部规则: {worldview.get('internal_rules', '')}

# Task (任务)
请为本书设计一个**{type_name}**角色的档案。

# Constraints (创作约束)
1.  **一致性**: 角色的能力体系、社会地位必须严格符合【世界观设定】。
2.  **立体感**: 性格必须包含"显性特征"与"隐性缺陷",拒绝完美的纸片人。
3.  **成长性**: 成长弧线需包含"起点-转折-终点"三个阶段,体现心智或能力的质变。
4.  **独特性**: 外貌和能力必须有独特的"记忆点",便于读者识别。

# Output Structure (输出结构)
请严格按照以下Markdown格式输出:

---
## 角色档案

### 1. 姓名
{角色的姓名,可补充绰号或代号}

### 2. 年龄
{具体年龄,注明世界观下的生理/心理状态}

### 3. 外貌描述
- **整体气质**:
- **五官特征**:
- **标志性装扮/记忆点**: {如:一道伤疤、特殊的瞳色、总是佩戴的破旧护身符等}

### 4. 性格特征
- **显性性格（表象）**: {他人眼中的样子,如:阳光开朗}
- **隐性性格（真相）**: {内心的真实底色,如:极度自私、抑郁}
- **核心缺陷/弱点**: {性格中最大的短板,这是剧情冲突的关键}

### 5. 故事背景
{简述身世、童年创伤或荣耀,以及当前处境的成因,解释其核心动机}

### 6. 能力描述
- **核心能力/职业**: {符合世界观的设定}
- **战斗/行事风格**:
- **特殊技能/绝招**:
- **能力限制/代价**: {使用力量的副作用,增加博弈感}

### 7. 成长弧线
- **前期（起点）**: {初始状态与目标}
- **中期（转折）**: {遭遇的重大变故与心态/能力变化}
- **后期（终点）**: {最终达到的高度或结局}

### 8. 人物关系 (JSON)
```json
{{
  "角色姓名": "当前角色的姓名",
  "relationships": [
    {{
      "target": "关联对象姓名（如果是新配角请直接编造）",
      "relation": "关系类型（如:宿敌、青梅竹马、师徒）",
      "attitude": "当前态度（如:嫉恨、暗慕、利用）",
      "trend": "关系走向（如:持续对立,最终决战后反派陨落/洗白）",
      "dynamic": "互动模式简述（如:表面互相挖苦,生死关头却把后背交给对方）"
    }}
  ]
}}
```

### 9. 其他
{补充核心执念、专属口头禅、随身物品或伏笔}

---
"""
    
    # 如果有自定义提示词,追加到基础提示词后
    if custom_prompt:
        base_prompt += f"\n\n# Custom Requirements (自定义要求)\n{custom_prompt}"
    
    return base_prompt
```

**修改generate_character方法** (`backend/app/services/ai_service.py`):

```python
@staticmethod
def generate_character(
    db: Session,
    api_config_id: int,
    project_id: int,
    character_type: str,
    model_name: str,
    custom_prompt: Optional[str] = None
) -> Dict[str, Any]:
    """
    生成角色(修复bug)
    
    Args:
        db: 数据库会话
        api_config_id: AI配置ID
        project_id: 项目ID
        character_type: 角色类型
        model_name: 模型名称
        custom_prompt: 自定义提示词
        
    Returns:
        Dict[str, Any]: 角色信息
        
    Raises:
        Exception: 生成失败时抛出异常
    """
    # 获取项目信息
    from app.services.project_service import ProjectService
    project = ProjectService.get_project_by_id(db, project_id)
    if not project:
        raise Exception("项目不存在")
    
    project_info = {
        'name': project.name,
        'theme': project.theme or '',
        'genre': project.genre or ''
    }
    
    # 修复bug:获取激活的世界观,而不是最新的
    from app.services.worldview_service import WorldviewService
    worldview = WorldviewService.get_active_worldview(db, project_id)
    if not worldview:
        raise Exception("项目没有激活的世界观,请先创建并激活世界观")
    
    worldview_dict = {
        'era_background': worldview.era_background or '',
        'geography': worldview.geography or '',
        'social_structure': worldview.social_structure or '',
        'internal_rules': worldview.internal_rules or '',
        'culture_customs': worldview.culture_customs or ''
    }
    
    # 修复bug:将角色类型添加到提示词中
    from app.utils.prompt_builder import PromptBuilder
    prompt = PromptBuilder.build_character_prompt(
        project_info, worldview_dict, character_type, custom_prompt
    )
    
    # 调用AI API(使用结构化输出)
    from app.schemas.ai_structured_output import CharacterStructuredOutput
    parsed_content, response_info = AIService.call_ai_api_structured(
        db=db,
        api_config_id=api_config_id,
        model_name=model_name,
        prompt=prompt,
        response_format=CharacterStructuredOutput,
        project_id=project_id
    )
    
    # 转换为字典
    character = parsed_content.model_dump()
    
    # 记录AI调用
    AIService.create_ai_call_record(
        db=db,
        api_config_id=api_config_id,
        call_type="character",
        model_name=model_name,
        user_input=f"角色类型: {character_type}",
        ai_response_raw=response_info.get('raw_content'),
        prompt_used=prompt,
        status="success",
        prompt_tokens=response_info.get('prompt_tokens'),
        completion_tokens=response_info.get('completion_tokens'),
        total_tokens=response_info.get('total_tokens'),
        duration_ms=response_info.get('duration_ms'),
        project_id=project_id
    )
    
    return character
```

#### 4.2.3 修复要点

1. 修复世界观查询:使用`get_active_worldview`获取激活的世界观
2. 修复角色类型使用:将角色类型添加到提示词中
3. 添加世界观的所有字段(包括geography和culture_customs)
4. 添加AI调用记录

---

### 4.3 其他生成器bug检查

#### 4.3.1 检查世界观生成器
检查`generate_worldview`方法,确认是否正确使用项目信息。

#### 4.3.2 检查大纲生成器
检查`generate_outline`方法,确认是否正确使用激活的世界观和角色信息。

#### 4.3.3 检查细纲生成器
检查`generate_detailed_outline`方法,确认是否正确使用激活的世界观。

#### 4.3.4 检查章节生成器
检查`generate_chapter`方法,确认是否正确使用激活的世界观。

**修复方案**:所有生成器都应该使用`get_active_worldview`获取激活的世界观,而不是获取最新的世界观。

---

## 5. 提示词优化

### 5.1 优化原则
根据`docs/AI小说生成Prompt模板.md`中的最新模板,优化所有生成器的提示词。

### 5.2 优化内容
1. **灵感生成器**:使用新的Role、Context、Task、Constraints结构
2. **世界观生成器**:使用新的结构化输出格式,包含时代背景、地理环境、社会结构、文化风俗、内部逻辑规则、长线伏笔等
3. **角色生成器**:使用新的结构化输出格式,包含姓名、年龄、外貌、性格、背景、能力、成长弧线、人物关系等
4. **场景生成器**:使用新的结构化输出格式,包含场景名称、类型、详细信息等
5. **大纲生成器**:使用新的结构化输出格式,包含核心总览、阶段性剧情大纲、核心伏笔与线索、势力与格局演变等
6. **细纲生成器**:使用新的结构化输出格式,包含章节标题、核心功能、剧情节奏拆解、细节补充等
7. **章节生成器**:使用新的结构化输出格式,包含核心设定、剧情记忆、剧情规划等

### 5.3 实现方案
所有提示词都按照`docs/AI小说生成Prompt模板.md`中的格式进行优化,确保:
1. 使用Role、Context、Task、Constraints结构
2. 输出格式清晰明确
3. 包含详细的创作要求
4. 支持自定义提示词

---

## 6. 数据库迁移

### 6.1 新增迁移文件

创建新的Alembic迁移文件:

```bash
alembic revision -m "add_ai_call_records_and_others_fields"
```

### 6.2 迁移内容

```python
"""add_ai_call_records_and_others_fields

Revision ID: 002
Revises: 001
Create Date: 2026-01-24

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '002'
down_revision = '001'
branch_labels = None
depends_on = None


def upgrade():
    # 创建AI调用记录表
    op.create_table(
        'ai_call_records',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('api_config_id', sa.Integer(), nullable=False),
        sa.Column('project_id', sa.Integer(), nullable=True),
        sa.Column('call_type', sa.String(length=50), nullable=False),
        sa.Column('model_name', sa.String(length=100), nullable=False),
        sa.Column('user_input', sa.Text(), nullable=True),
        sa.Column('ai_response_raw', sa.Text(), nullable=True),
        sa.Column('prompt_used', sa.Text(), nullable=True),
        sa.Column('status', sa.String(length=20), nullable=False),
        sa.Column('error_message', sa.Text(), nullable=True),
        sa.Column('prompt_tokens', sa.Integer(), nullable=True),
        sa.Column('completion_tokens', sa.Integer(), nullable=True),
        sa.Column('total_tokens', sa.Integer(), nullable=True),
        sa.Column('duration_ms', sa.Integer(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.PrimaryKeyConstraint('id')
    )
    
    # 创建索引
    op.create_index('idx_ai_call_records_api_config_id', 'ai_call_records', ['api_config_id'])
    op.create_index('idx_ai_call_records_project_id', 'ai_call_records', ['project_id'])
    op.create_index('idx_ai_call_records_call_type', 'ai_call_records', ['call_type'])
    op.create_index('idx_ai_call_records_created_at', 'ai_call_records', ['created_at'])
    op.create_index('idx_ai_call_records_status', 'ai_call_records', ['status'])
    
    # 为worldviews表添加others字段
    op.add_column('worldviews', sa.Column('others', sa.Text(), nullable=True))
    
    # 为characters表添加others字段
    op.add_column('characters', sa.Column('others', sa.Text(), nullable=True))
    
    # 为scenes表添加others字段
    op.add_column('scenes', sa.Column('others', sa.Text(), nullable=True))
    
    # 修改detailed_outlines表的chapter_number字段为可选
    op.alter_column('detailed_outlines', 'chapter_number',
                   existing_type=sa.Integer(),
                   nullable=True)


def downgrade():
    # 删除AI调用记录表
    op.drop_index('idx_ai_call_records_status', table_name='ai_call_records')
    op.drop_index('idx_ai_call_records_created_at', table_name='ai_call_records')
    op.drop_index('idx_ai_call_records_call_type', table_name='ai_call_records')
    op.drop_index('idx_ai_call_records_project_id', table_name='ai_call_records')
    op.drop_index('idx_ai_call_records_api_config_id', table_name='ai_call_records')
    op.drop_table('ai_call_records')
    
    # 删除others字段
    op.drop_column('worldviews', 'others')
    op.drop_column('characters', 'others')
    op.drop_column('scenes', 'others')
    
    # 恢复detailed_outlines表的chapter_number字段为必填
    op.alter_column('detailed_outlines', 'chapter_number',
                   existing_type=sa.Integer(),
                   nullable=False)
```

---

## 7. 测试计划

### 7.1 单元测试
为所有新增和修改的功能编写单元测试:
1. AI调用记录相关测试
2. 场景生成器测试
3. 结构化输出测试
4. Bug修复验证测试

### 7.2 集成测试
测试各个生成器的完整流程:
1. 世界观生成器(使用结构化输出)
2. 角色生成器(使用激活的世界观和角色类型)
3. 场景生成器(新增功能)
4. 大纲生成器
5. 细纲生成器(不强制绑定章节序号)
6. 章节生成器(支持前文和后续细纲)

### 7.3 API测试
使用Postman或Swagger UI测试所有API接口:
1. 普通对话功能(验证bug修复)
2. 所有生成器接口(验证新增功能)
3. AI调用记录查询接口

---

## 8. 部署说明

### 8.1 数据库迁移
```bash
cd backend
alembic upgrade head
```

### 8.2 依赖更新
确保`requirements.txt`包含所有必要的依赖:
- openai (最新版本,支持结构化输出)
- pydantic (最新版本)

### 8.3 环境变量配置
确保`.env`文件包含所有必要的配置:
- 数据库连接信息
- AI API配置

### 8.4 启动服务
```bash
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

## 9. 总结

### 9.1 新增功能
1. AI生成器支持自定义提示词
2. 新增场景生成功能
3. 新增AI调用记录功能
4. 支持结构化输出
5. 细纲生成不强制绑定章节序号
6. 章节生成支持前文和后续细纲

### 9.2 Bug修复
1. 修复AI普通对话功能500错误
2. 修复创建角色时未使用激活世界观的问题
3. 修复角色类型未使用到提示词的问题
4. 检查并修复其他生成器的类似问题

### 9.3 提示词优化
根据最新的Prompt模板优化所有生成器的提示词,确保输出质量和一致性。

---

### 9.4 代码优化（2026-01-25）

#### 9.4.1 场景生成器优化
1. **移除无用参数**：
   - 移除 `scene_type` 参数（未在提示词中使用）
   - 移除 `count` 参数（当前只支持生成单个场景）

2. **简化返回格式**：
   - 从返回场景列表改为返回单个场景对象
   - `SceneGeneratorResponse.scenes` 改为 `SceneGeneratorResponse.scene`

3. **简化结构化输出**：
   - `SceneStructuredOutput` 只包含数据库模型的字段：`name`, `scene_type`, `description`, `others`
   - 移除了详细的子字段（geography, atmosphere等），这些内容包含在 `description` 字段中以Markdown格式存储

4. **类型注解优化**：
   - 所有生成器方法添加完整的类型注解
   - 使用 `TYPE_CHECKING` 导入模型类型，避免循环导入

5. **参数传递优化**：
   - 所有生成器方法使用完整对象传递信息，而非使用 `dict`
   - `build_scene_prompt` 接收 `project: NovelProject`, `worldview: Worldview`, `existing_scenes: List[Scene]`

6. **默认值优化**：
   - 结构化输出中原本默认值为 `None` 的 `Optional[str]` 字段改为空字符串 `""`
   - 保留 `Optional` 类型，只修改默认值

---

**文档版本**: 1.1
**创建日期**: 2026-01-24
**最后更新**: 2026-01-25