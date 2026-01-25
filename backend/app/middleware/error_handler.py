"""
错误处理中间件模块
统一处理应用中的各种异常，返回标准化的错误响应
"""
import traceback

from fastapi import Request, status
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
import logging

from app.utils.response import error_response

# 配置日志
logger = logging.getLogger(__name__)


async def error_handler(request: Request, call_next):
    """
    全局异常处理中间件
    
    捕获应用中的所有异常，返回标准化的错误响应
    记录错误日志以便调试
    
    Args:
        request: FastAPI请求对象
        call_next: 下一个中间件或路由处理函数
        
    Returns:
        JSONResponse: 标准格式的错误响应
    """
    try:
        response = await call_next(request)
        return response
    except ValueError as e:
        # 值错误（如参数验证失败）
        logger.error(f"ValueError: {str(e)}")
        logger.error(traceback.format_exc())
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content=error_response(message=str(e), code=400).dict()
        )
    except KeyError as e:
        # 键错误（如缺少必需字段）
        logger.error(f"KeyError: {str(e)}")
        logger.error(traceback.format_exc())
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content=error_response(message=f"缺少必需字段: {str(e)}", code=400).dict()
        )
    except SQLAlchemyError as e:
        # 数据库错误
        logger.error(f"DatabaseError: {str(e)}")
        logger.error(traceback.format_exc())
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=error_response(message="数据库操作失败", code=500).dict()
        )
    except Exception as e:
        # 其他未捕获的异常
        logger.error(f"UnexpectedError: {str(e)}", exc_info=True)
        logger.error(traceback.format_exc())
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=error_response(message="服务器内部错误", code=500).dict()
        )