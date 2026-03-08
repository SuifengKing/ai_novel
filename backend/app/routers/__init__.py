"""
API路由模块初始化文件
用于导出所有的路由
"""

from app.routers.projects import router as projects_router
from app.routers.worldviews import router as worldviews_router
from app.routers.scenes import router as scenes_router
from app.routers.characters import router as characters_router
from app.routers.outlines import router as outlines_router
from app.routers.detailed_outlines import router as detailed_outlines_router
from app.routers.chapters import router as chapters_router
from app.routers.ai import router as ai_router
from app.routers.inspirations import router as inspirations_router
from app.routers.role_templates import router as role_templates_router

__all__ = [
    "projects_router",
    "worldviews_router",
    "scenes_router",
    "characters_router",
    "outlines_router",
    "detailed_outlines_router",
    "chapters_router",
    "ai_router",
    "inspirations_router",
    "role_templates_router",
]