"""
AI生成器相关的Pydantic模型
用于请求参数验证和响应数据序列化
"""

from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field, ConfigDict


# ==================== 灵感生成器 ====================

class InspirationGeneratorRequest(BaseModel):
    """
    灵感生成器请求模型
    
    用于验证灵感生成器的请求参数
    
    Attributes:
        api_config_id: AI配置ID，必填
        input: 用户输入的想法或关键词，必填
        count: 需要生成的灵感数量，可选，默认为3
        model_name: 模型名称，可选，默认为gpt-3.5-turbo
        custom_prompt: 自定义提示词，可选
    """
    model_config = ConfigDict(protected_namespaces=())
    
    api_config_id: int = Field(..., description="AI配置ID")
    input: str = Field(..., min_length=1, description="用户输入的想法或关键词")
    count: int = Field(3, ge=1, le=10, description="需要生成的灵感数量")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")


class InspirationItem(BaseModel):
    """
    灵感项模型
    
    用于表示单个灵感项
    
    Attributes:
        type: 灵感类型（plot-情节、character-角色、setting-设定等）
        content: 灵感内容
    """
    type: str = Field(..., description="灵感类型")
    content: str = Field(..., description="灵感内容")


class InspirationGeneratorResponse(BaseModel):
    """
    灵感生成器响应模型
    
    用于返回灵感生成结果
    
    Attributes:
        inspirations: 灵感列表
    """
    inspirations: List[InspirationItem] = Field(..., description="灵感列表")


# ==================== 世界观生成器 ====================

class WorldviewGeneratorRequest(BaseModel):
    """
    世界观生成器请求模型
    
    用于验证世界观生成器的请求参数
    
    Attributes:
        api_config_id: AI配置ID，必填
        project_id: 项目ID，必填
        model_name: 模型名称，可选，默认为gpt-3.5-turbo
        custom_prompt: 自定义提示词，可选
    """
    model_config = ConfigDict(protected_namespaces=())
    
    api_config_id: int = Field(..., description="AI配置ID")
    project_id: int = Field(..., description="项目ID")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")


class WorldviewGeneratorResponse(BaseModel):
    """
    世界观生成器响应模型
    
    用于返回世界观生成结果
    
    Attributes:
        era_background: 时代背景
        geography: 地理环境
        social_structure: 社会结构
        culture_customs: 文化风俗
        internal_rules: 内部逻辑规则
    """
    era_background: str = Field(..., description="时代背景")
    geography: str = Field(..., description="地理环境")
    social_structure: str = Field(..., description="社会结构")
    culture_customs: str = Field(..., description="文化风俗")
    internal_rules: str = Field(..., description="内部逻辑规则")


# ==================== 角色生成器 ====================

class CharacterGeneratorRequest(BaseModel):
    """
    角色生成器请求模型
    
    用于验证角色生成器的请求参数
    
    Attributes:
        api_config_id: AI配置ID，必填
        project_id: 项目ID，必填
        character_type: 角色类型（protagonist-主角、antagonist-反派、supporting-配角等），可选
        model_name: 模型名称，可选，默认为gpt-3.5-turbo
        custom_prompt: 自定义提示词，可选
    """
    model_config = ConfigDict(protected_namespaces=())
    
    api_config_id: int = Field(..., description="AI配置ID")
    project_id: int = Field(..., description="项目ID")
    character_type: Optional[str] = Field("protagonist", description="角色类型")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")


class CharacterGeneratorResponse(BaseModel):
    """
    角色生成器响应模型
    
    用于返回角色生成结果
    
    Attributes:
        name: 角色姓名
        age: 年龄
        appearance: 外貌描述
        personality: 性格特征
        background_story: 故事背景
        abilities: 能力描述
        growth_arc: 成长弧线
        relationships: 人物关系网络
    """
    name: str = Field(..., description="角色姓名")
    age: Optional[int] = Field(None, description="年龄")
    appearance: str = Field(..., description="外貌描述")
    personality: str = Field(..., description="性格特征")
    background_story: str = Field(..., description="故事背景")
    abilities: str = Field(..., description="能力描述")
    growth_arc: str = Field(..., description="成长弧线")
    relationships: Dict[str, List[str]] = Field(default_factory=dict, description="人物关系网络")


# ==================== 大纲生成器 ====================

class OutlineGeneratorRequest(BaseModel):
    """
    大纲生成器请求模型
    
    用于验证大纲生成器的请求参数
    
    Attributes:
        api_config_id: AI配置ID，必填
        project_id: 项目ID，必填
        character_ids: 角色ID列表，可选
        model_name: 模型名称，可选，默认为gpt-3.5-turbo
        custom_prompt: 自定义提示词，可选
    """
    model_config = ConfigDict(protected_namespaces=())
    
    api_config_id: int = Field(..., description="AI配置ID")
    project_id: int = Field(..., description="项目ID")
    character_ids: Optional[List[int]] = Field(default_factory=list, description="角色ID列表")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")


class ChapterSummary(BaseModel):
    """
    章节摘要模型
    
    用于表示大纲中的章节摘要
    
    Attributes:
        number: 章节序号
        title: 章节标题
        summary: 章节摘要
    """
    number: int = Field(..., description="章节序号")
    title: str = Field(..., description="章节标题")
    summary: str = Field(..., description="章节摘要")


class OutlineStructure(BaseModel):
    """
    大纲结构模型
    
    用于表示大纲的结构化数据
    
    Attributes:
        chapters: 章节列表
    """
    chapters: List[ChapterSummary] = Field(..., description="章节列表")


class OutlineGeneratorResponse(BaseModel):
    """
    大纲生成器响应模型
    
    用于返回大纲生成结果
    
    Attributes:
        content: 大纲内容
        structure: 大纲结构
    """
    content: str = Field(..., description="大纲内容")
    structure: OutlineStructure = Field(..., description="大纲结构")


# ==================== 细纲生成器 ====================

class DetailedOutlineGeneratorRequest(BaseModel):
    """
    细纲生成器请求模型
    
    用于验证细纲生成器的请求参数
    
    Attributes:
        api_config_id: AI配置ID，必填
        project_id: 项目ID，必填
        outline_id: 大纲ID，必填
        chapter_count: 需要生成的章节数量，可选，默认为10
        model_name: 模型名称，可选，默认为gpt-3.5-turbo
        custom_prompt: 自定义提示词，可选
    """
    model_config = ConfigDict(protected_namespaces=())
    
    api_config_id: int = Field(..., description="AI配置ID")
    project_id: int = Field(..., description="项目ID")
    outline_id: int = Field(..., description="大纲ID")
    chapter_count: int = Field(10, ge=1, le=50, description="需要生成的章节数量")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")


class DetailedOutlineItem(BaseModel):
    """
    细纲项模型
    
    用于表示单个章节的细纲
    
    Attributes:
        chapter_number: 章节序号
        content: 细纲内容
    """
    chapter_number: int = Field(..., description="章节序号")
    content: str = Field(..., description="细纲内容")


class DetailedOutlineGeneratorResponse(BaseModel):
    """
    细纲生成器响应模型
    
    用于返回细纲生成结果
    
    Attributes:
        detailed_outlines: 细纲列表
    """
    detailed_outlines: List[DetailedOutlineItem] = Field(..., description="细纲列表")


# ==================== 章节生成器 ====================

class ChapterGeneratorRequest(BaseModel):
    """
    章节生成器请求模型
    
    用于验证章节生成器的请求参数
    
    Attributes:
        api_config_id: AI配置ID，必填
        project_id: 项目ID，必填
        detailed_outline_id: 细纲ID，必填
        context_chapter_count: 需要包含的前几章数量，可选，默认为3
        future_outline_count: 需要包含的后续细纲数量，可选，默认为3
        model_name: 模型名称，可选，默认为gpt-3.5-turbo
        custom_prompt: 自定义提示词，可选
    """
    model_config = ConfigDict(protected_namespaces=())
    
    api_config_id: int = Field(..., description="AI配置ID")
    project_id: int = Field(..., description="项目ID")
    detailed_outline_id: int = Field(..., description="细纲ID")
    context_chapter_count: int = Field(3, ge=0, le=10, description="需要包含的前几章数量")
    future_outline_count: int = Field(3, ge=0, le=10, description="需要包含的后续细纲数量")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")


class ChapterGeneratorResponse(BaseModel):
    """
    章节生成器响应模型
    
    用于返回章节生成结果
    
    Attributes:
        chapter_number: 章节序号
        title: 章节标题
        content: 章节内容
    """
    chapter_number: int = Field(..., description="章节序号")
    title: str = Field(..., description="章节标题")
    content: str = Field(..., description="章节内容")


# ==================== 场景生成器 ====================

class SceneGeneratorRequest(BaseModel):
    """
    场景生成器请求模型
    
    用于验证场景生成器的请求参数
    
    Attributes:
        api_config_id: AI配置ID，必填
        project_id: 项目ID，必填
        scene_type: 场景类型，可选
        input: 用户输入的场景描述或提示，可选
        count: 需要生成的场景数量，可选，默认为1
        model_name: 模型名称，可选，默认为gpt-3.5-turbo
        custom_prompt: 自定义提示词，可选
    """
    model_config = ConfigDict(protected_namespaces=())
    
    api_config_id: int = Field(..., description="AI配置ID")
    project_id: int = Field(..., description="项目ID")
    scene_type: Optional[str] = Field(None, description="场景类型")
    input: Optional[str] = Field(None, description="用户输入的场景描述或提示")
    count: int = Field(1, ge=1, le=5, description="需要生成的场景数量")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")


class SceneGeneratorResponse(BaseModel):
    """
    场景生成器响应模型
    
    用于返回场景生成结果
    
    Attributes:
        scenes: 场景列表
    """
    scenes: List[Dict[str, Any]] = Field(..., description="场景列表")