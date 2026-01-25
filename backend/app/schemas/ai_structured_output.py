"""
AI结构化输出的Pydantic模型
用于定义AI返回的数据结构，支持OpenAI的结构化输出功能
"""

from typing import Any, Optional
from pydantic import BaseModel, Field


# ==================== 世界观结构化输出 ====================

class WorldviewStructuredOutput(BaseModel):
    """
    世界观结构化输出模型
    
    用于定义世界观生成的结构化输出格式
    """
    era_background: str = Field(description="时代背景")
    geography: str = Field(description="地理环境")
    social_structure: str = Field(description="社会结构")
    culture_customs: str = Field(description="文化风俗")
    internal_rules: str = Field(description="内部逻辑规则")
    others: Optional[str] = Field(default="", description="其他信息（用于AI结构化输出的额外内容）")


# ==================== 角色结构化输出 ====================

class CharacterStructuredOutput(BaseModel):
    """
    角色结构化输出模型
    
    用于定义角色生成的结构化输出格式
    """
    name: str = Field(description="角色姓名")
    age: Optional[int] = Field(default=None, description="年龄")
    appearance: str = Field(description="外貌描述")
    personality: str = Field(description="性格特征")
    background_story: str = Field(description="故事背景")
    abilities: str = Field(description="能力描述")
    growth_arc: str = Field(description="成长弧线")
    relationships: Any = Field(default_factory=list, description="人物关系")
    others: Optional[str] = Field(default="", description="其他信息（用于AI结构化输出的额外内容）")


# ==================== 场景结构化输出 ====================

class SceneStructuredOutput(BaseModel):
    """
    场景结构化输出模型
    
    用于定义场景生成的结构化输出格式
    """
    name: str = Field(description="场景名称")
    scene_type: str = Field(description="场景类型")
    description: str = Field(description="场景描述（包含地理、氛围、建筑、生态等所有详细信息）")
    others: Optional[str] = Field(default="", description="其他信息（用于AI结构化输出的额外内容）")


if __name__ == '__main__':
    print()
