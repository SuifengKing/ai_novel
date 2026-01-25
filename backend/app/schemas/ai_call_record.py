"""
AI调用记录相关的Pydantic模型
用于请求参数验证和响应数据序列化
"""

from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field, ConfigDict


class AICallRecordResponse(BaseModel):
    """
    AI调用记录响应模型
    
    用于返回AI调用记录信息
    
    Attributes:
        id: 记录ID
        api_config_id: AI配置ID
        project_id: 项目ID
        call_type: 调用类型
        model_name: 模型名称
        ai_response_raw: AI原始响应
        prompt_used: 使用的提示词
        status: 调用状态
        error_message: 错误信息
        prompt_tokens: 提示词使用的token数量
        completion_tokens: 完成内容使用的token数量
        total_tokens: 总共使用的token数量
        duration_ms: 调用耗时
        created_at: 创建时间
    """
    model_config = ConfigDict(protected_namespaces=())
    
    id: int = Field(..., description="记录ID")
    api_config_id: int = Field(..., description="AI配置ID")
    project_id: Optional[int] = Field(None, description="项目ID")
    call_type: str = Field(..., description="调用类型")
    model_name: str = Field(..., description="模型名称")
    ai_response_raw: Optional[str] = Field(None, description="AI原始响应")
    prompt_used: Optional[str] = Field(None, description="使用的提示词")
    status: str = Field(..., description="调用状态")
    error_message: Optional[str] = Field(None, description="错误信息")
    prompt_tokens: Optional[int] = Field(None, description="提示词使用的token数量")
    completion_tokens: Optional[int] = Field(None, description="完成内容使用的token数量")
    total_tokens: Optional[int] = Field(None, description="总共使用的token数量")
    duration_ms: Optional[int] = Field(None, description="调用耗时")
    created_at: datetime = Field(..., description="创建时间")


class AICallRecordListResponse(BaseModel):
    """
    AI调用记录列表响应模型
    
    用于返回AI调用记录列表
    
    Attributes:
        items: 记录列表
        total: 总数
        page: 当前页
        page_size: 每页数量
        total_pages: 总页数
    """
    items: List[AICallRecordResponse] = Field(..., description="记录列表")
    total: int = Field(..., description="总数")
    page: int = Field(..., description="当前页")
    page_size: int = Field(..., description="每页数量")
    total_pages: int = Field(..., description="总页数")


class AICallRecordQueryParams(BaseModel):
    """
    AI调用记录查询参数模型
    
    用于查询AI调用记录
    
    Attributes:
        page: 页码
        page_size: 每页数量
        sort_by: 排序字段
        sort_order: 排序方向
        call_type: 调用类型过滤
        status: 状态过滤
        project_id: 项目ID过滤
        api_config_id: API配置ID过滤
    """
    page: int = Field(1, ge=1, description="页码")
    page_size: int = Field(20, ge=1, le=100, description="每页数量")
    sort_by: str = Field("created_at", description="排序字段")
    sort_order: str = Field("desc", pattern="^(asc|desc)$", description="排序方向")
    call_type: Optional[str] = Field(None, description="调用类型过滤")
    status: Optional[str] = Field(None, description="状态过滤")
    project_id: Optional[int] = Field(None, description="项目ID过滤")
    api_config_id: Optional[int] = Field(None, description="API配置ID过滤")