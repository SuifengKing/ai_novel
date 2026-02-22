"""
灵感相关的Pydantic模型
用于请求参数验证和响应数据序列化
"""

from datetime import datetime
from typing import Optional, List, Any
from pydantic import BaseModel, Field, ConfigDict


class InspirationCreate(BaseModel):
    """
    创建灵感请求模型
    
    用于生成并保存灵感
    
    Attributes:
        api_config_id: AI配置ID，必填
        custom_prompt: 自定义提示词，必填
        count: 生成数量，可选，默认3
        model_name: 模型名称，可选，默认gpt-3.5-turbo
        keywords: 关键词列表，可选
        style: 风格，可选（支持预设或用户自定义）
        title: 灵感标题，可选
    """
    api_config_id: int = Field(..., description="AI配置ID")
    custom_prompt: str = Field(..., min_length=1, description="自定义提示词")
    count: int = Field(3, ge=1, le=10, description="生成数量")
    model_name: Optional[str] = Field("gpt-3.5-turbo", description="模型名称")
    keywords: Optional[List[str]] = Field(None, description="关键词列表")
    style: Optional[str] = Field(None, max_length=100, description="风格（可选，支持预设或用户自定义）")
    title: Optional[str] = Field(None, max_length=255, description="灵感标题")


class InspirationUpdate(BaseModel):
    """
    更新灵感请求模型
    
    用于更新灵感内容
    
    Attributes:
        title: 灵感标题，可选
        content: 灵感内容，可选
        keywords: 关键词列表，可选
        style: 风格，可选
    """
    title: Optional[str] = Field(None, max_length=255, description="灵感标题")
    content: Optional[str] = Field(None, description="灵感内容")
    keywords: Optional[List[str]] = Field(None, description="关键词列表")
    style: Optional[str] = Field(None, max_length=100, description="风格")


class InspirationFavorite(BaseModel):
    """
    切换收藏状态请求模型
    
    Attributes:
        is_favorite: 是否收藏
    """
    is_favorite: bool = Field(..., description="是否收藏")


class InspirationResponse(BaseModel):
    """
    灵感响应模型
    
    用于返回灵感详细信息
    
    Attributes:
        id: 灵感ID
        title: 灵感标题
        content: 灵感内容
        keywords: 关键词列表
        style: 风格
        custom_prompt: 自定义提示词
        api_config_id: AI配置ID
        model_name: 模型名称
        is_favorite: 是否收藏
        created_at: 创建时间
        updated_at: 更新时间
    """
    model_config = ConfigDict(from_attributes=True)
    
    id: int = Field(..., description="灵感ID")
    title: str = Field(..., description="灵感标题")
    content: str = Field(..., description="灵感内容")
    keywords: Optional[List[str]] = Field(None, description="关键词列表")
    style: Optional[str] = Field(None, description="风格")
    custom_prompt: Optional[str] = Field(None, description="自定义提示词")
    api_config_id: Optional[int] = Field(None, description="AI配置ID")
    model_name: Optional[str] = Field(None, description="模型名称")
    is_favorite: bool = Field(..., description="是否收藏")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")


class InspirationListResponse(BaseModel):
    """
    灵感列表响应模型
    
    用于返回分页的灵感列表
    
    Attributes:
        items: 灵感列表
        total: 总数量
        page: 当前页码
        page_size: 每页数量
        total_pages: 总页数
    """
    items: List[InspirationResponse] = Field(..., description="灵感列表")
    total: int = Field(..., description="总数量")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页数量")
    total_pages: int = Field(..., description="总页数")


class InspirationQueryParams(BaseModel):
    """
    灵感查询参数模型
    
    用于验证查询灵感列表时的参数
    
    Attributes:
        page: 页码，默认为1
        page_size: 每页数量，默认为20，最大100
        sort_by: 排序字段，默认为created_at
        sort_order: 排序方向，默认为desc
        is_favorite: 是否只查询收藏，可选
        style: 风格过滤，可选
        keyword: 关键词搜索，可选
    """
    page: int = Field(1, ge=1, description="页码，从1开始")
    page_size: int = Field(20, ge=1, le=100, description="每页数量，最大100")
    sort_by: str = Field("created_at", description="排序字段")
    sort_order: str = Field("desc", pattern="^(asc|desc)$", description="排序方向")
    is_favorite: Optional[bool] = Field(None, description="是否只查询收藏")
    style: Optional[str] = Field(None, description="风格过滤")
    keyword: Optional[str] = Field(None, description="关键词搜索")
