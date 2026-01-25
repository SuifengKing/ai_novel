"""
角色相关的Pydantic模型
用于请求参数验证和响应数据序列化
"""

from datetime import datetime
from typing import Optional, Dict, Any, Union
from pydantic import BaseModel, Field, ConfigDict, field_validator
import json


class CharacterCreate(BaseModel):
    """
    创建角色的请求模型
    
    用于验证创建角色时的请求参数
    
    Attributes:
        name: 角色姓名，必填
        age: 年龄，可选
        appearance: 外貌描述，可选
        personality: 性格特征，可选
        background_story: 故事背景，可选
        abilities: 能力描述，可选
        growth_arc: 成长弧线，可选
        relationships: 人物关系网络，可选（JSON格式）
        others: 其他信息，可选
    """
    name: str = Field(..., min_length=1, max_length=255, description="角色姓名")
    age: Optional[int] = Field(None, ge=0, description="年龄")
    appearance: Optional[str] = Field(None, description="外貌描述")
    personality: Optional[str] = Field(None, description="性格特征")
    background_story: Optional[str] = Field(None, description="故事背景")
    abilities: Optional[str] = Field(None, description="能力描述")
    growth_arc: Optional[str] = Field(None, description="成长弧线")
    relationships: Optional[Dict[str, Any]] = Field(None, description="人物关系网络")
    others: Optional[str] = Field(None, description="其他信息（用于AI结构化输出的额外内容）")


class CharacterUpdate(BaseModel):
    """
    更新角色的请求模型
    
    用于验证更新角色时的请求参数
    所有字段都是可选的
    
    Attributes:
        name: 角色姓名，可选
        age: 年龄，可选
        appearance: 外貌描述，可选
        personality: 性格特征，可选
        background_story: 故事背景，可选
        abilities: 能力描述，可选
        growth_arc: 成长弧线，可选
        relationships: 人物关系网络，可选（JSON格式）
        others: 其他信息，可选
    """
    name: Optional[str] = Field(None, min_length=1, max_length=255, description="角色姓名")
    age: Optional[int] = Field(None, ge=0, description="年龄")
    appearance: Optional[str] = Field(None, description="外貌描述")
    personality: Optional[str] = Field(None, description="性格特征")
    background_story: Optional[str] = Field(None, description="故事背景")
    abilities: Optional[str] = Field(None, description="能力描述")
    growth_arc: Optional[str] = Field(None, description="成长弧线")
    relationships: Optional[Dict[str, Any]] = Field(None, description="人物关系网络")
    others: Optional[str] = Field(None, description="其他信息（用于AI结构化输出的额外内容）")


class CharacterResponse(BaseModel):
    """
    角色响应模型
    
    用于返回角色的详细信息
    
    Attributes:
        id: 角色ID
        project_id: 关联的小说项目ID
        version: 版本号
        name: 角色姓名
        age: 年龄
        appearance: 外貌描述
        personality: 性格特征
        background_story: 故事背景
        abilities: 能力描述
        growth_arc: 成长弧线
        relationships: 人物关系网络
        others: 其他信息
        created_at: 创建时间
        updated_at: 更新时间
    """
    model_config = ConfigDict(from_attributes=True)
    
    id: int = Field(..., description="角色ID")
    project_id: int = Field(..., description="关联的小说项目ID")
    version: int = Field(..., description="版本号")
    name: str = Field(..., description="角色姓名")
    age: Optional[int] = Field(None, description="年龄")
    appearance: Optional[str] = Field(None, description="外貌描述")
    personality: Optional[str] = Field(None, description="性格特征")
    background_story: Optional[str] = Field(None, description="故事背景")
    abilities: Optional[str] = Field(None, description="能力描述")
    growth_arc: Optional[str] = Field(None, description="成长弧线")
    relationships: Optional[Dict[str, Any]] = Field(None, description="人物关系网络")
    others: Optional[str] = Field(None, description="其他信息（用于AI结构化输出的额外内容）")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")
    
    @field_validator('relationships', mode='before')
    @classmethod
    def parse_relationships(cls, v: Union[str, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        """
        解析relationships字段，支持JSON字符串和字典格式
        
        Args:
            v: relationships字段的值，可以是JSON字符串或字典
            
        Returns:
            解析后的字典，如果输入为None或空字符串则返回None
        """
        if v is None:
            return None
        if isinstance(v, str):
            if v.strip() == '':
                return None
            try:
                return json.loads(v)
            except json.JSONDecodeError:
                return None
        return v


class CharacterListResponse(BaseModel):
    """
    角色列表响应模型
    
    用于返回分页的角色列表
    
    Attributes:
        items: 角色列表
        total: 总数量
        page: 当前页码
        page_size: 每页数量
        total_pages: 总页数
    """
    items: list[CharacterResponse] = Field(..., description="角色列表")
    total: int = Field(..., description="总数量")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页数量")
    total_pages: int = Field(..., description="总页数")


class CharacterQueryParams(BaseModel):
    """
    角色查询参数模型
    
    用于验证查询角色列表时的参数
    
    Attributes:
        page: 页码，默认为1
        page_size: 每页数量，默认为20，最大100
        sort_by: 排序字段，默认为created_at
        sort_order: 排序方向，默认为desc
    """
    page: int = Field(1, ge=1, description="页码，从1开始")
    page_size: int = Field(20, ge=1, le=100, description="每页数量，最大100")
    sort_by: str = Field("created_at", description="排序字段")
    sort_order: str = Field("desc", pattern="^(asc|desc)$", description="排序方向")