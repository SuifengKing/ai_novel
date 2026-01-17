"""
AI对话消息相关的Pydantic模型
用于请求参数验证和响应数据序列化
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class AIChatMessageCreate(BaseModel):
    """
    创建AI对话消息的请求模型
    
    用于验证创建AI对话消息时的请求参数
    
    Attributes:
        role: 角色（user、assistant、system），必填
        content: 消息内容，必填
        model_name: 模型名称（如 gpt-3.5-turbo、gpt-4），可选，默认为 gpt-3.5-turbo
    """
    model_config = ConfigDict(protected_namespaces=())
    
    role: str = Field(..., pattern="^(user|assistant|system)$", description="角色")
    content: str = Field(..., min_length=1, description="消息内容")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称，如 gpt-3.5-turbo、gpt-4")


class AIChatMessageResponse(BaseModel):
    """
    AI对话消息响应模型
    
    用于返回AI对话消息的详细信息
    
    Attributes:
        id: 消息ID
        session_id: 会话ID
        role: 角色
        content: 消息内容
        created_at: 创建时间
    """
    model_config = ConfigDict(from_attributes=True)
    
    id: int = Field(..., description="消息ID")
    session_id: int = Field(..., description="会话ID")
    role: str = Field(..., description="角色")
    content: str = Field(..., description="消息内容")
    created_at: datetime = Field(..., description="创建时间")


class AIChatMessageListResponse(BaseModel):
    """
    AI对话消息列表响应模型
    
    用于返回分页的AI对话消息列表
    
    Attributes:
        items: 消息列表
        total: 总数量
        page: 当前页码
        page_size: 每页数量
        total_pages: 总页数
    """
    items: list[AIChatMessageResponse] = Field(..., description="消息列表")
    total: int = Field(..., description="总数量")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页数量")
    total_pages: int = Field(..., description="总页数")


class AIChatMessageQueryParams(BaseModel):
    """
    AI对话消息查询参数模型
    
    用于验证查询AI对话消息列表时的参数
    
    Attributes:
        page: 页码，默认为1
        page_size: 每页数量，默认为20，最大100
        sort_by: 排序字段，默认为created_at
        sort_order: 排序方向，默认为asc
        role: 角色过滤，可选
    """
    page: int = Field(1, ge=1, description="页码，从1开始")
    page_size: int = Field(20, ge=1, le=100, description="每页数量，最大100")
    sort_by: str = Field("created_at", description="排序字段")
    sort_order: str = Field("asc", pattern="^(asc|desc)$", description="排序方向")
    role: Optional[str] = Field(None, pattern="^(user|assistant|system)$", description="角色过滤")