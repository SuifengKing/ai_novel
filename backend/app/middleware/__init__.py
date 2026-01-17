"""
中间件包
"""

from app.middleware.error_handler import error_handler

__all__ = ["error_handler"]