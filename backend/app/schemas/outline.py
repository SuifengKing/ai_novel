"""
大纲相关的Pydantic模型
用于请求参数验证和响应数据序列化
"""

from datetime import datetime
from typing import Optional, Dict, Any, Union
from pydantic import BaseModel, Field, ConfigDict, field_validator
import json


class OutlineCreate(BaseModel):
    """
    创建大纲的请求模型
    
    用于验证创建大纲时的请求参数
    
    Attributes:
        content: 大纲内容，必填
        structure: 大纲结构（JSON格式），可选
        is_active: 是否激活，默认为False
    """
    content: str = Field(..., min_length=1, description="大纲内容")
    structure: Optional[Dict[str, Any]] = Field(None, description="大纲结构")
    is_active: bool = Field(False, description="是否为当前激活的大纲")


class OutlineUpdate(BaseModel):
    """
    更新大纲的请求模型
    
    用于验证更新大纲时的请求参数
    所有字段都是可选的
    
    Attributes:
        content: 大纲内容，可选
        structure: 大纲结构（JSON格式），可选
        is_active: 是否激活，可选
    """
    content: Optional[str] = Field(None, min_length=1, description="大纲内容")
    structure: Optional[Dict[str, Any]] = Field(None, description="大纲结构")
    is_active: Optional[bool] = Field(None, description="是否为当前激活的大纲")


class OutlineResponse(BaseModel):
    """
    大纲响应模型
    
    用于返回大纲的详细信息
    
    Attributes:
        id: 大纲ID
        project_id: 关联的小说项目ID
        content: 大纲内容
        structure: 大纲结构
        is_active: 是否激活
        created_at: 创建时间
        updated_at: 更新时间
    """
    model_config = ConfigDict(from_attributes=True)
    
    id: int = Field(..., description="大纲ID")
    project_id: int = Field(..., description="关联的小说项目ID")
    content: str = Field(..., description="大纲内容")
    structure: Optional[Dict[str, Any]] = Field(None, description="大纲结构")
    is_active: bool = Field(..., description="是否为当前激活的大纲")
    created_at: datetime = Field(..., description="创建时间")
    updated_at: datetime = Field(..., description="更新时间")
    
    @field_validator('structure', mode='before')
    @classmethod
    def parse_structure(cls, v: Union[str, Dict[str, Any], None]) -> Optional[Dict[str, Any]]:
        """
        解析structure字段，支持JSON字符串和字典格式
        
        Args:
            v: structure字段的值，可以是JSON字符串或字典
            
        Returns:
            解析后的字典，如果输入为None或空字符串则返回None
        """
        if v is None:
            return None
        if isinstance(v, str):
            if v.strip() == '':
                return None
            try:
                return json.loads(v)
            except json.JSONDecodeError:
                return None
        return v


class OutlineListResponse(BaseModel):
    """
    大纲列表响应模型
    
    用于返回分页的大纲列表
    
    Attributes:
        items: 大纲列表
        total: 总数量
        page: 当前页码
        page_size: 每页数量
        total_pages: 总页数
    """
    items: list[OutlineResponse] = Field(..., description="大纲列表")
    total: int = Field(..., description="总数量")
    page: int = Field(..., description="当前页码")
    page_size: int = Field(..., description="每页数量")
    total_pages: int = Field(..., description="总页数")


class OutlineQueryParams(BaseModel):
    """
    大纲查询参数模型
    
    用于验证查询大纲列表时的参数
    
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