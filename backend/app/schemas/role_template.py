# -*- coding: utf-8 -*-
"""
角色模板相关的Pydantic模型
用于请求参数验证和响应数据序列化
支持版本历史管理和系统模板保护
"""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict


class RoleTemplateCreate(BaseModel):
    """
    创建角色模板的请求模型
    
    用于验证创建角色模板时的请求参数
    
    Attributes:
        name: 模板名称，必填
        description: 模板描述，可选
        system_prompt: 系统提示词，必填
        is_active: 是否启用，默认为True
    """
    name: str = Field(..., min_length=1, max_length=255, description="模板名称")
    description: Optional[str] = Field(None, description="模板描述")
    system_prompt: str = Field(..., min_length=1, description="系统提示词内容")
    is_active: bool = Field(True, description="是否启用")
    
    # 以下字段仅供系统内部使用，前端不应传递
    default_for: Optional[str] = Field(None, max_length=50, description="默认用于哪个生成器（仅系统模板）")
    template_key: Optional[str] = Field(None, max_length=100, description="模板标识（自动生成）")
    is_system: Optional[bool] = Field(None, description="是否为系统模板（仅内部使用）")


class RoleTemplateUpdate(BaseModel):
    """
    更新角色模板的请求模型
    
    用于验证更新角色模板时的请求参数
    更新时会自动创建新版本，原版本保留为历史
    
    Attributes:
        name: 模板名称，可选
        description: 模板描述，可选
        system_prompt: 系统提示词，可选
        default_for: 默认用于哪个生成器，可选
        is_active: 是否启用，可选
    """
    name: Optional[str] = Field(None, min_length=1, max_length=255, description="模板名称")
    description: Optional[str] = Field(None, description="模板描述")
    system_prompt: Optional[str] = Field(None, min_length=1, description="系统提示词内容")
    default_for: Optional[str] = Field(None, max_length=50, description="默认用于哪个生成器")
    is_active: Optional[bool] = Field(None, description="是否启用")


class RoleTemplateResponse(BaseModel):
    """
    角色模板响应模型
    
    用于返回角色模板的详细信息
    
    Attributes:
        id: 模板ID
        name: 模板名称
        description: 模板描述
        system_prompt: 系统提示词
        default_for: 默认用于哪个生成器
        template_key: 模板标识键
        version: 版本号
        is_current: 是否为当前版本
        is_system: 是否为系统模板
        is_active: 是否启用
        created_at: 创建时间
        updated_at: 更新时间
    """
    model_config = ConfigDict(from_attributes=True)
    
    id: int = Field(..., description="模板ID")
    name: str = Field(..., description="模板名称")
    description: Optional[str] = Field(None, description="模板描述")
    system_prompt: str = Field(..., description="系统提示词内容")
    default_for: Optional[str] = Field(None, description="默认用于哪个生成器")
    template_key: Optional[str] = Field(None, description="模板标识键")
    version: int = Field(..., description="版本号")
    is_current: bool = Field(True, description="是否为当前版本")
    is_system: bool = Field(False, description="是否为系统模板")
    is_active: bool = Field(..., description="是否启用")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")


class RoleTemplateListResponse(BaseModel):
    """
    角色模板列表响应模型
    
    用于返回分页的角色模板列表（仅当前版本）
    
    Attributes:
        items: 模板列表
        total: 总数量
        page: 当前页码
        page_size: 每页数量
        total_pages: 总页数
    """
    items: List[RoleTemplateResponse] = Field(..., description="模板列表")
    total: int = Field(..., description="总数量")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页数量")
    total_pages: int = Field(..., description="总页数")


class RoleTemplateVersionResponse(BaseModel):
    """
    角色模板版本响应模型
    
    用于返回单个版本的详细信息
    
    Attributes:
        id: 模板ID
        version: 版本号
        name: 模板名称
        system_prompt: 系统提示词
        is_current: 是否为当前版本
        created_at: 创建时间
        updated_at: 更新时间
    """
    model_config = ConfigDict(from_attributes=True)
    
    id: int = Field(..., description="模板ID")
    version: int = Field(..., description="版本号")
    name: str = Field(..., description="模板名称")
    system_prompt: str = Field(..., description="系统提示词内容")
    is_current: bool = Field(..., description="是否为当前版本")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")


class RoleTemplateVersionListResponse(BaseModel):
    """
    角色模板版本列表响应模型
    
    用于返回指定模板的所有历史版本
    
    Attributes:
        template_key: 模板标识键
        current_version: 当前版本号
        versions: 版本列表
    """
    template_key: str = Field(..., description="模板标识键")
    current_version: int = Field(..., description="当前版本号")
    versions: List[RoleTemplateVersionResponse] = Field(..., description="版本列表")


class RoleTemplateQueryParams(BaseModel):
    """
    角色模板查询参数模型
    
    用于验证查询角色模板列表时的参数
    
    Attributes:
        page: 页码，默认为1
        page_size: 每页数量，默认为20，最大100
        sort_by: 排序字段，默认为created_at
        sort_order: 排序方向，默认为desc
        name: 模板名称过滤，可选
        default_for: 默认用于哪个生成器过滤，可选
        is_active: 是否启用过滤，可选
        is_system: 是否系统模板过滤，可选
    """
    page: int = Field(1, ge=1, description="页码，从1开始")
    page_size: int = Field(20, ge=1, le=100, description="每页数量，最大100")
    sort_by: str = Field("created_at", description="排序字段")
    sort_order: str = Field("desc", pattern="^(asc|desc)$", description="排序方向")
    name: Optional[str] = Field(None, description="模板名称过滤")
    default_for: Optional[str] = Field(None, description="默认用于哪个生成器过滤")
    is_active: Optional[bool] = Field(None, description="是否启用过滤")
    is_system: Optional[bool] = Field(None, description="是否系统模板过滤")