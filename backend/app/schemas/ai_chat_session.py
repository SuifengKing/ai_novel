"""
AI对话会话相关的Pydantic模型
用于请求参数验证和响应数据序列化
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class AIChatSessionCreate(BaseModel):
    """
    创建AI对话会话的请求模型
    
    用于验证创建AI对话会话时的请求参数
    
    Attributes:
        template_id: 使用的模板ID，可选
        api_config_id: 使用的API配置ID，必填
        session_name: 会话名称，可选
    """
    template_id: Optional[int] = Field(None, description="使用的模板ID")
    api_config_id: int = Field(..., description="使用的API配置ID")
    session_name: Optional[str] = Field(None, max_length=255, description="会话名称")


class AIChatSessionUpdate(BaseModel):
    """
    更新AI对话会话的请求模型
    
    用于验证更新AI对话会话时的请求参数
    所有字段都是可选的
    
    Attributes:
        template_id: 使用的模板ID，可选
        session_name: 会话名称，可选
    """
    template_id: Optional[int] = Field(None, description="使用的模板ID")
    session_name: Optional[str] = Field(None, max_length=255, description="会话名称")


class AIChatSessionResponse(BaseModel):
    """
    AI对话会话响应模型
    
    用于返回AI对话会话的详细信息
    
    Attributes:
        id: 会话ID
        template_id: 使用的模板ID
        api_config_id: 使用的API配置ID
        session_name: 会话名称
        created_at: 创建时间
        updated_at: 更新时间
    """
    model_config = ConfigDict(from_attributes=True)
    
    id: int = Field(..., description="会话ID")
    template_id: Optional[int] = Field(None, description="使用的模板ID")
    api_config_id: int = Field(..., description="使用的API配置ID")
    session_name: Optional[str] = Field(None, description="会话名称")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")


class AIChatSessionListResponse(BaseModel):
    """
    AI对话会话列表响应模型
    
    用于返回分页的AI对话会话列表
    
    Attributes:
        items: 会话列表
        total: 总数量
        page: 当前页码
        page_size: 每页数量
        total_pages: 总页数
    """
    items: list[AIChatSessionResponse] = Field(..., description="会话列表")
    total: int = Field(..., description="总数量")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页数量")
    total_pages: int = Field(..., description="总页数")


class AIChatSessionQueryParams(BaseModel):
    """
    AI对话会话查询参数模型
    
    用于验证查询AI对话会话列表时的参数
    
    Attributes:
        page: 页码，默认为1
        page_size: 每页数量，默认为20，最大100
        sort_by: 排序字段，默认为created_at
        sort_order: 排序方向，默认为desc
        template_id: 模板ID过滤，可选
        api_config_id: API配置ID过滤，可选
    """
    page: int = Field(1, ge=1, description="页码，从1开始")
    page_size: int = Field(20, ge=1, le=100, description="每页数量，最大100")
    sort_by: str = Field("created_at", description="排序字段")
    sort_order: str = Field("desc", pattern="^(asc|desc)$", description="排序方向")
    template_id: Optional[int] = Field(None, description="模板ID过滤")
    api_config_id: Optional[int] = Field(None, description="API配置ID过滤")