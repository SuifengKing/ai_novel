"""
细纲相关的Pydantic模型
用于请求参数验证和响应数据序列化
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class DetailedOutlineCreate(BaseModel):
    """
    创建细纲的请求模型
    
    用于验证创建细纲时的请求参数
    
    Attributes:
        outline_id: 关联的大纲ID，可选
        chapter_number: 章节序号，可选（因为细纲可能一次性生成多个章节）
        content: 细纲内容，必填
    """
    outline_id: Optional[int] = Field(None, description="关联的大纲ID")
    chapter_number: Optional[int] = Field(None, ge=1, description="章节序号（可选，因为细纲可能一次性生成多个章节）")
    content: str = Field(..., min_length=1, description="细纲内容")


class DetailedOutlineUpdate(BaseModel):
    """
    更新细纲的请求模型
    
    用于验证更新细纲时的请求参数
    所有字段都是可选的
    
    Attributes:
        outline_id: 关联的大纲ID，可选
        chapter_number: 章节序号，可选
        content: 细纲内容，可选
    """
    outline_id: Optional[int] = Field(None, description="关联的大纲ID")
    chapter_number: Optional[int] = Field(None, ge=1, description="章节序号")
    content: Optional[str] = Field(None, min_length=1, description="细纲内容")


class DetailedOutlineResponse(BaseModel):
    """
    细纲响应模型
    
    用于返回细纲的详细信息
    
    Attributes:
        id: 细纲ID
        project_id: 关联的小说项目ID
        outline_id: 关联的大纲ID
        version: 版本号
        chapter_number: 章节序号（可选）
        content: 细纲内容
        created_at: 创建时间
        updated_at: 更新时间
    """
    model_config = ConfigDict(from_attributes=True)
    
    id: int = Field(..., description="细纲ID")
    project_id: int = Field(..., description="关联的小说项目ID")
    outline_id: Optional[int] = Field(None, description="关联的大纲ID")
    version: int = Field(..., description="版本号")
    chapter_number: Optional[int] = Field(None, description="章节序号（可选，因为细纲可能一次性生成多个章节）")
    content: str = Field(..., description="细纲内容")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")


class DetailedOutlineListResponse(BaseModel):
    """
    细纲列表响应模型
    
    用于返回分页的细纲列表
    
    Attributes:
        items: 细纲列表
        total: 总数量
        page: 当前页码
        page_size: 每页数量
        total_pages: 总页数
    """
    items: list[DetailedOutlineResponse] = Field(..., description="细纲列表")
    total: int = Field(..., description="总数量")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页数量")
    total_pages: int = Field(..., description="总页数")


class DetailedOutlineQueryParams(BaseModel):
    """
    细纲查询参数模型
    
    用于验证查询细纲列表时的参数
    
    Attributes:
        page: 页码，默认为1
        page_size: 每页数量，默认为20，最大100
        sort_by: 排序字段，默认为chapter_number
        sort_order: 排序方向，默认为asc
        outline_id: 大纲ID过滤，可选
    """
    page: int = Field(1, ge=1, description="页码，从1开始")
    page_size: int = Field(20, ge=1, le=100, description="每页数量，最大100")
    sort_by: str = Field("chapter_number", description="排序字段")
    sort_order: str = Field("asc", pattern="^(asc|desc)$", description="排序方向")
    outline_id: Optional[int] = Field(None, description="大纲ID过滤")