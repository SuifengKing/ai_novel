"""
Pydantic模型模块初始化文件
用于导出所有的Schema模型
"""

# 小说项目相关
from app.schemas.novel_project import (
    NovelProjectCreate,
    NovelProjectUpdate,
    NovelProjectResponse,
    NovelProjectListResponse,
    NovelProjectQueryParams
)

# 世界观相关
from app.schemas.worldview import (
    WorldviewCreate,
    WorldviewUpdate,
    WorldviewResponse,
    WorldviewListResponse,
    WorldviewQueryParams
)

# 场景相关
from app.schemas.scene import (
    SceneCreate,
    SceneUpdate,
    SceneResponse,
    SceneListResponse,
    SceneQueryParams
)

# 角色相关
from app.schemas.character import (
    CharacterCreate,
    CharacterUpdate,
    CharacterResponse,
    CharacterListResponse,
    CharacterQueryParams
)

# 大纲相关
from app.schemas.outline import (
    OutlineCreate,
    OutlineUpdate,
    OutlineResponse,
    OutlineListResponse,
    OutlineQueryParams
)

# 细纲相关
from app.schemas.detailed_outline import (
    DetailedOutlineCreate,
    DetailedOutlineUpdate,
    DetailedOutlineResponse,
    DetailedOutlineListResponse,
    DetailedOutlineQueryParams
)

# 章节相关
from app.schemas.chapter import (
    ChapterCreate,
    ChapterUpdate,
    ChapterResponse,
    ChapterListResponse,
    ChapterQueryParams
)

# AI API配置相关
from app.schemas.ai_api_config import (
    AIAPIConfigCreate,
    AIAPIConfigUpdate,
    AIAPIConfigResponse,
    AIAPIConfigListResponse,
    AIAPIConfigQueryParams,
    ModelListResponse,
    ModelInfo
)

# AI对话模板相关
from app.schemas.ai_chat_template import (
    AIChatTemplateCreate,
    AIChatTemplateUpdate,
    AIChatTemplateResponse,
    AIChatTemplateListResponse,
    AIChatTemplateQueryParams
)

# AI对话会话相关
from app.schemas.ai_chat_session import (
    AIChatSessionCreate,
    AIChatSessionUpdate,
    AIChatSessionResponse,
    AIChatSessionListResponse,
    AIChatSessionQueryParams
)

# AI对话消息相关
from app.schemas.ai_chat_message import (
    AIChatMessageCreate,
    AIChatMessageResponse,
    AIChatMessageListResponse,
    AIChatMessageQueryParams
)

# AI调用记录相关
from app.schemas.ai_call_record import (
    AICallRecordResponse,
    AICallRecordListResponse,
    AICallRecordQueryParams
)

# 角色模板相关
from app.schemas.role_template import (
    RoleTemplateCreate,
    RoleTemplateUpdate,
    RoleTemplateResponse,
    RoleTemplateListResponse,
    RoleTemplateQueryParams
)

__all__ = [
    # 小说项目
    "NovelProjectCreate",
    "NovelProjectUpdate",
    "NovelProjectResponse",
    "NovelProjectListResponse",
    "NovelProjectQueryParams",
    
    # 世界观
    "WorldviewCreate",
    "WorldviewUpdate",
    "WorldviewResponse",
    "WorldviewListResponse",
    "WorldviewQueryParams",
    
    # 场景
    "SceneCreate",
    "SceneUpdate",
    "SceneResponse",
    "SceneListResponse",
    "SceneQueryParams",
    
    # 角色
    "CharacterCreate",
    "CharacterUpdate",
    "CharacterResponse",
    "CharacterListResponse",
    "CharacterQueryParams",
    
    # 大纲
    "OutlineCreate",
    "OutlineUpdate",
    "OutlineResponse",
    "OutlineListResponse",
    "OutlineQueryParams",
    
    # 细纲
    "DetailedOutlineCreate",
    "DetailedOutlineUpdate",
    "DetailedOutlineResponse",
    "DetailedOutlineListResponse",
    "DetailedOutlineQueryParams",
    
    # 章节
    "ChapterCreate",
    "ChapterUpdate",
    "ChapterResponse",
    "ChapterListResponse",
    "ChapterQueryParams",
    
    # AI API配置
    "AIAPIConfigCreate",
    "AIAPIConfigUpdate",
    "AIAPIConfigResponse",
    "AIAPIConfigListResponse",
    "AIAPIConfigQueryParams",
    "ModelListResponse",
    "ModelInfo",
    
    # AI对话模板
    "AIChatTemplateCreate",
    "AIChatTemplateUpdate",
    "AIChatTemplateResponse",
    "AIChatTemplateListResponse",
    "AIChatTemplateQueryParams",
    
    # AI对话会话
    "AIChatSessionCreate",
    "AIChatSessionUpdate",
    "AIChatSessionResponse",
    "AIChatSessionListResponse",
    "AIChatSessionQueryParams",
    
    # AI对话消息
    "AIChatMessageCreate",
    "AIChatMessageResponse",
    "AIChatMessageListResponse",
    "AIChatMessageQueryParams",
    
    # AI调用记录
    "AICallRecordResponse",
    "AICallRecordListResponse",
    "AICallRecordQueryParams",
    
    # 角色模板
    "RoleTemplateCreate",
    "RoleTemplateUpdate",
    "RoleTemplateResponse",
    "RoleTemplateListResponse",
    "RoleTemplateQueryParams",
]