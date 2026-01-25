"""
AI结构化输出的Pydantic模型
用于定义AI返回的数据结构，支持OpenAI的结构化输出功能
"""

from typing import List, Optional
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
    others: Optional[str] = Field(None, description="其他信息（用于AI结构化输出的额外内容）")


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
    others: Optional[str] = Field(None, description="其他信息（用于AI结构化输出的额外内容）")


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
    environment_features: Optional[str] = Field(None, description="环境特征")
    visual_architecture: Optional[str] = Field(None, description="视觉与建筑")
    sensory_details: Optional[str] = Field(None, description="感官细节")
    controlling_force: Optional[str] = Field(None, description="控制势力/生物")
    survival_rules: Optional[str] = Field(None, description="生存法则/特殊规则")
    resources_output: Optional[str] = Field(None, description="资源与产出")
    core_function: Optional[str] = Field(None, description="核心功能")
    potential_crisis: Optional[str] = Field(None, description="潜在危机/冲突点")
    hidden_secret: Optional[str] = Field(None, description="隐藏秘密/伏笔")
    entry_conditions: Optional[str] = Field(None, description="进出条件")
    time_flow: Optional[str] = Field(None, description="时间流速")
    scene_evolution: Optional[str] = Field(None, description="场景演化")
    others: Optional[str] = Field(None, description="其他信息（用于AI结构化输出的额外内容）")