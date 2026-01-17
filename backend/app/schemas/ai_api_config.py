"""
AI API配置相关的Pydantic模型
用于请求参数验证和响应数据序列化
"""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict


class AIAPIConfigCreate(BaseModel):
    """
    创建AI API配置的请求模型
    
    用于验证创建AI API配置时的请求参数
    
    Attributes:
        provider_name: 服务商名称，必填
        api_url: API URL，必填
        api_key: API Key，必填
        is_enabled: 是否启用，默认为True
    """
    provider_name: str = Field(..., min_length=1, max_length=100, description="服务商名称")
    api_url: str = Field(..., min_length=1, max_length=500, description="API URL")
    api_key: str = Field(..., min_length=1, max_length=500, description="API Key")
    is_enabled: bool = Field(True, description="是否启用")


class AIAPIConfigUpdate(BaseModel):
    """
    更新AI API配置的请求模型
    
    用于验证更新AI API配置时的请求参数
    所有字段都是可选的
    
    Attributes:
        provider_name: 服务商名称，可选
        api_url: API URL，可选
        api_key: API Key，可选
        is_enabled: 是否启用，可选
    """
    provider_name: Optional[str] = Field(None, min_length=1, max_length=100, description="服务商名称")
    api_url: Optional[str] = Field(None, min_length=1, max_length=500, description="API URL")
    api_key: Optional[str] = Field(None, min_length=1, max_length=500, description="API Key")
    is_enabled: Optional[bool] = Field(None, description="是否启用")


class AIAPIConfigResponse(BaseModel):
    """
    AI API配置响应模型
    
    用于返回AI API配置的详细信息
    
    Attributes:
        id: 配置ID
        provider_name: 服务商名称
        api_url: API URL
        api_key: API Key（脱敏）
        is_enabled: 是否启用
        created_at: 创建时间
        updated_at: 更新时间
    """
    model_config = ConfigDict(from_attributes=True)
    
    id: int = Field(..., description="配置ID")
    provider_name: str = Field(..., description="服务商名称")
    api_url: str = Field(..., description="API URL")
    api_key: str = Field(..., description="API Key")
    is_enabled: bool = Field(..., description="是否启用")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")


class AIAPIConfigListResponse(BaseModel):
    """
    AI API配置列表响应模型
    
    用于返回分页的AI API配置列表
    
    Attributes:
        items: 配置列表
        total: 总数量
        page: 当前页码
        page_size: 每页数量
        total_pages: 总页数
    """
    items: list[AIAPIConfigResponse] = Field(..., description="配置列表")
    total: int = Field(..., description="总数量")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页数量")
    total_pages: int = Field(..., description="总页数")


class AIAPIConfigQueryParams(BaseModel):
    """
    AI API配置查询参数模型
    
    用于验证查询AI API配置列表时的参数
    
    Attributes:
        page: 页码，默认为1
        page_size: 每页数量，默认为20，最大100
        sort_by: 排序字段，默认为created_at
        sort_order: 排序方向，默认为desc
        provider_name: 服务商名称过滤，可选
        is_enabled: 是否启用过滤，可选
    """
    page: int = Field(1, ge=1, description="页码，从1开始")
    page_size: int = Field(20, ge=1, le=100, description="每页数量，最大100")
    sort_by: str = Field("created_at", description="排序字段")
    sort_order: str = Field("desc", pattern="^(asc|desc)$", description="排序方向")
    provider_name: Optional[str] = Field(None, description="服务商名称过滤")
    is_enabled: Optional[bool] = Field(None, description="是否启用过滤")


class ModelInfo(BaseModel):
    """
    模型信息模型
    
    用于返回单个模型的信息
    
    Attributes:
        id: 模型ID
        name: 模型名称
        description: 模型描述
    """
    id: str = Field(..., description="模型ID")
    name: str = Field(..., description="模型名称")
    description: Optional[str] = Field(None, description="模型描述")


class ModelListResponse(BaseModel):
    """
    模型列表响应模型
    
    用于返回可用的模型列表
    
    Attributes:
        models: 模型列表
        total: 总数量
    """
    models: List[ModelInfo] = Field(..., description="模型列表")
    total: int = Field(..., description="总数量")