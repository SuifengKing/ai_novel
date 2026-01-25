"""
场景相关的Pydantic模型
用于请求参数验证和响应数据序列化
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class SceneCreate(BaseModel):
    """
    创建场景的请求模型
    
    用于验证创建场景时的请求参数
    
    Attributes:
        name: 场景名称，必填
        description: 场景描述，可选
        scene_type: 场景类型，可选
        others: 其他信息，可选
    """
    name: str = Field(..., min_length=1, max_length=255, description="场景名称")
    description: Optional[str] = Field(None, description="场景描述")
    scene_type: Optional[str] = Field(None, max_length=100, description="场景类型")
    others: Optional[str] = Field(None, description="其他信息（用于AI结构化输出的额外内容）")


class SceneUpdate(BaseModel):
    """
    更新场景的请求模型
    
    用于验证更新场景时的请求参数
    所有字段都是可选的
    
    Attributes:
        name: 场景名称，可选
        description: 场景描述，可选
        scene_type: 场景类型，可选
        others: 其他信息，可选
    """
    name: Optional[str] = Field(None, min_length=1, max_length=255, description="场景名称")
    description: Optional[str] = Field(None, description="场景描述")
    scene_type: Optional[str] = Field(None, max_length=100, description="场景类型")
    others: Optional[str] = Field(None, description="其他信息（用于AI结构化输出的额外内容）")


class SceneResponse(BaseModel):
    """
    场景响应模型
    
    用于返回场景的详细信息
    
    Attributes:
        id: 场景ID
        project_id: 关联的小说项目ID
        version: 版本号
        name: 场景名称
        description: 场景描述
        scene_type: 场景类型
        others: 其他信息
        created_at: 创建时间
        updated_at: 更新时间
    """
    model_config = ConfigDict(from_attributes=True)
    
    id: int = Field(..., description="场景ID")
    project_id: int = Field(..., description="关联的小说项目ID")
    version: int = Field(..., description="版本号")
    name: str = Field(..., description="场景名称")
    description: Optional[str] = Field(None, description="场景描述")
    scene_type: Optional[str] = Field(None, description="场景类型")
    others: Optional[str] = Field(None, description="其他信息（用于AI结构化输出的额外内容）")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")


class SceneListResponse(BaseModel):
    """
    场景列表响应模型
    
    用于返回分页的场景列表
    
    Attributes:
        items: 场景列表
        total: 总数量
        page: 当前页码
        page_size: 每页数量
        total_pages: 总页数
    """
    items: list[SceneResponse] = Field(..., description="场景列表")
    total: int = Field(..., description="总数量")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页数量")
    total_pages: int = Field(..., description="总页数")


class SceneQueryParams(BaseModel):
    """
    场景查询参数模型
    
    用于验证查询场景列表时的参数
    
    Attributes:
        page: 页码，默认为1
        page_size: 每页数量，默认为20，最大100
        sort_by: 排序字段，默认为created_at
        sort_order: 排序方向，默认为desc
        scene_type: 场景类型过滤，可选
    """
    page: int = Field(1, ge=1, description="页码，从1开始")
    page_size: int = Field(20, ge=1, le=100, description="每页数量，最大100")
    sort_by: str = Field("created_at", description="排序字段")
    sort_order: str = Field("desc", pattern="^(asc|desc)$", description="排序方向")
    scene_type: Optional[str] = Field(None, description="场景类型过滤")