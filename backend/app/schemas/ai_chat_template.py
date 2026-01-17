"""
AI对话模板相关的Pydantic模型
用于请求参数验证和响应数据序列化
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class AIChatTemplateCreate(BaseModel):
    """
    创建AI对话模板的请求模型
    
    用于验证创建AI对话模板时的请求参数
    
    Attributes:
        name: 模板名称，必填
        role_setting: 角色设定，可选
        system_prompt: 系统提示词，可选
    """
    name: str = Field(..., min_length=1, max_length=255, description="模板名称")
    role_setting: Optional[str] = Field(None, description="角色设定")
    system_prompt: Optional[str] = Field(None, description="系统提示词")


class AIChatTemplateUpdate(BaseModel):
    """
    更新AI对话模板的请求模型
    
    用于验证更新AI对话模板时的请求参数
    所有字段都是可选的
    
    Attributes:
        name: 模板名称，可选
        role_setting: 角色设定，可选
        system_prompt: 系统提示词，可选
    """
    name: Optional[str] = Field(None, min_length=1, max_length=255, description="模板名称")
    role_setting: Optional[str] = Field(None, description="角色设定")
    system_prompt: Optional[str] = Field(None, description="系统提示词")


class AIChatTemplateResponse(BaseModel):
    """
    AI对话模板响应模型
    
    用于返回AI对话模板的详细信息
    
    Attributes:
        id: 模板ID
        name: 模板名称
        role_setting: 角色设定
        system_prompt: 系统提示词
        created_at: 创建时间
        updated_at: 更新时间
    """
    model_config = ConfigDict(from_attributes=True)
    
    id: int = Field(..., description="模板ID")
    name: str = Field(..., description="模板名称")
    role_setting: Optional[str] = Field(None, description="角色设定")
    system_prompt: Optional[str] = Field(None, description="系统提示词")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")


class AIChatTemplateListResponse(BaseModel):
    """
    AI对话模板列表响应模型
    
    用于返回分页的AI对话模板列表
    
    Attributes:
        items: 模板列表
        total: 总数量
        page: 当前页码
        page_size: 每页数量
        total_pages: 总页数
    """
    items: list[AIChatTemplateResponse] = Field(..., description="模板列表")
    total: int = Field(..., description="总数量")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页数量")
    total_pages: int = Field(..., description="总页数")


class AIChatTemplateQueryParams(BaseModel):
    """
    AI对话模板查询参数模型
    
    用于验证查询AI对话模板列表时的参数
    
    Attributes:
        page: 页码，默认为1
        page_size: 每页数量，默认为20，最大100
        sort_by: 排序字段，默认为created_at
        sort_order: 排序方向，默认为desc
        name: 模板名称过滤，可选
    """
    page: int = Field(1, ge=1, description="页码，从1开始")
    page_size: int = Field(20, ge=1, le=100, description="每页数量，最大100")
    sort_by: str = Field("created_at", description="排序字段")
    sort_order: str = Field("desc", pattern="^(asc|desc)$", description="排序方向")
    name: Optional[str] = Field(None, description="模板名称过滤")