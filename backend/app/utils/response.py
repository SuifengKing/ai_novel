"""
统一API响应格式工具模块
提供标准化的成功和失败响应格式
"""

from typing import Any, Optional, Generic, TypeVar
from pydantic import BaseModel

# 定义泛型类型变量
T = TypeVar('T')


class ApiResponse(BaseModel, Generic[T]):
    """
    统一API响应模型
    
    所有API接口都使用这个格式返回响应
    包含状态码、消息和数据
    
    Attributes:
        code: HTTP状态码或业务状态码
        message: 响应消息描述
        data: 响应数据，可以是任意类型
    """
    code: int
    message: str
    data: Optional[T] = None


def success_response(data: Any = None, message: str = "success", code: int = 200) -> ApiResponse:
    """
    生成成功响应
    
    Args:
        data: 响应数据，默认为None
        message: 成功消息，默认为"success"
        code: 状态码，默认为200
        
    Returns:
        ApiResponse: 标准格式的成功响应对象
    """
    return ApiResponse(code=code, message=message, data=data)


def error_response(message: str, code: int = 400) -> ApiResponse:
    """
    生成错误响应
    
    Args:
        message: 错误消息描述
        code: 错误状态码，默认为400
        
    Returns:
        ApiResponse: 标准格式的错误响应对象
    """
    return ApiResponse(code=code, message=message, data=None)