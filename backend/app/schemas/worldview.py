"""
世界观相关的Pydantic模型
用于请求参数验证和响应数据序列化
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class WorldviewCreate(BaseModel):
    """
    创建世界观的请求模型
    
    用于验证创建世界观时的请求参数
    
    Attributes:
        era_background: 时代背景，可选
        geography: 地理环境，可选
        social_structure: 社会结构，可选
        culture_customs: 文化风俗，可选
        internal_rules: 内部逻辑规则，可选
        others: 其他信息，可选
        is_active: 是否激活，默认为False
    """
    era_background: Optional[str] = Field(None, description="时代背景")
    geography: Optional[str] = Field(None, description="地理环境")
    social_structure: Optional[str] = Field(None, description="社会结构")
    culture_customs: Optional[str] = Field(None, description="文化风俗")
    internal_rules: Optional[str] = Field(None, description="内部逻辑规则")
    others: Optional[str] = Field(None, description="其他信息（用于AI结构化输出的额外内容）")
    is_active: bool = Field(False, description="是否为当前激活的世界观")


class WorldviewUpdate(BaseModel):
    """
    更新世界观的请求模型
    
    用于验证更新世界观时的请求参数
    所有字段都是可选的
    
    Attributes:
        era_background: 时代背景，可选
        geography: 地理环境，可选
        social_structure: 社会结构，可选
        culture_customs: 文化风俗，可选
        internal_rules: 内部逻辑规则，可选
        others: 其他信息，可选
        is_active: 是否激活，可选
    """
    era_background: Optional[str] = Field(None, description="时代背景")
    geography: Optional[str] = Field(None, description="地理环境")
    social_structure: Optional[str] = Field(None, description="社会结构")
    culture_customs: Optional[str] = Field(None, description="文化风俗")
    internal_rules: Optional[str] = Field(None, description="内部逻辑规则")
    others: Optional[str] = Field(None, description="其他信息（用于AI结构化输出的额外内容）")
    is_active: Optional[bool] = Field(None, description="是否为当前激活的世界观")


class WorldviewResponse(BaseModel):
    """
    世界观响应模型
    
    用于返回世界观的详细信息
    
    Attributes:
        id: 世界观ID
        project_id: 关联的小说项目ID
        version: 版本号
        era_background: 时代背景
        geography: 地理环境
        social_structure: 社会结构
        culture_customs: 文化风俗
        internal_rules: 内部逻辑规则
        others: 其他信息
        is_active: 是否激活
        created_at: 创建时间
        updated_at: 更新时间
    """
    model_config = ConfigDict(from_attributes=True)
    
    id: int = Field(..., description="世界观ID")
    project_id: int = Field(..., description="关联的小说项目ID")
    version: int = Field(..., description="版本号")
    era_background: Optional[str] = Field(None, description="时代背景")
    geography: Optional[str] = Field(None, description="地理环境")
    social_structure: Optional[str] = Field(None, description="社会结构")
    culture_customs: Optional[str] = Field(None, description="文化风俗")
    internal_rules: Optional[str] = Field(None, description="内部逻辑规则")
    others: Optional[str] = Field(None, description="其他信息（用于AI结构化输出的额外内容）")
    is_active: bool = Field(..., description="是否为当前激活的世界观")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")


class WorldviewListResponse(BaseModel):
    """
    世界观列表响应模型
    
    用于返回分页的世界观列表
    
    Attributes:
        items: 世界观列表
        total: 总数量
        page: 当前页码
        page_size: 每页数量
        total_pages: 总页数
    """
    items: list[WorldviewResponse] = Field(..., description="世界观列表")
    total: int = Field(..., description="总数量")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页数量")
    total_pages: int = Field(..., description="总页数")


class WorldviewQueryParams(BaseModel):
    """
    世界观查询参数模型
    
    用于验证查询世界观列表时的参数
    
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