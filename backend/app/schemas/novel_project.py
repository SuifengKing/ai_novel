"""
小说项目相关的Pydantic模型
用于请求参数验证和响应数据序列化
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class NovelProjectCreate(BaseModel):
    """
    创建小说项目的请求模型
    
    用于验证创建小说项目时的请求参数
    
    Attributes:
        name: 项目名称，必填
        theme: 主题设定，可选
        genre: 小说类型，可选
        description: 项目描述，可选
    """
    name: str = Field(..., min_length=1, max_length=255, description="项目名称")
    theme: Optional[str] = Field(None, description="主题设定")
    genre: Optional[str] = Field(None, max_length=100, description="小说类型")
    description: Optional[str] = Field(None, description="项目描述")


class NovelProjectUpdate(BaseModel):
    """
    更新小说项目的请求模型
    
    用于验证更新小说项目时的请求参数
    所有字段都是可选的
    
    Attributes:
        name: 项目名称，可选
        theme: 主题设定，可选
        genre: 小说类型，可选
        description: 项目描述，可选
    """
    name: Optional[str] = Field(None, min_length=1, max_length=255, description="项目名称")
    theme: Optional[str] = Field(None, description="主题设定")
    genre: Optional[str] = Field(None, max_length=100, description="小说类型")
    description: Optional[str] = Field(None, description="项目描述")


class NovelProjectResponse(BaseModel):
    """
    小说项目响应模型
    
    用于返回小说项目的详细信息
    
    Attributes:
        id: 项目ID
        name: 项目名称
        theme: 主题设定
        genre: 小说类型
        description: 项目描述
        created_at: 创建时间
        updated_at: 更新时间
    """
    model_config = ConfigDict(from_attributes=True)
    
    id: int = Field(..., description="项目ID")
    name: str = Field(..., description="项目名称")
    theme: Optional[str] = Field(None, description="主题设定")
    genre: Optional[str] = Field(None, description="小说类型")
    description: Optional[str] = Field(None, description="项目描述")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")


class NovelProjectListResponse(BaseModel):
    """
    小说项目列表响应模型
    
    用于返回分页的小说项目列表
    
    Attributes:
        items: 项目列表
        total: 总数量
        page: 当前页码
        page_size: 每页数量
        total_pages: 总页数
    """
    items: list[NovelProjectResponse] = Field(..., description="项目列表")
    total: int = Field(..., description="总数量")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页数量")
    total_pages: int = Field(..., description="总页数")


class NovelProjectQueryParams(BaseModel):
    """
    小说项目查询参数模型
    
    用于验证查询小说项目列表时的参数
    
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