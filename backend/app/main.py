"""
FastAPI应用主入口文件
负责初始化FastAPI应用、配置路由和中间件
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.config import settings
from app.middleware import error_handler
from app.utils.response import success_response

# 创建FastAPI应用实例
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI小说创作工具后端API",
    docs_url="/docs",  # Swagger UI文档地址
    redoc_url="/redoc"  # ReDoc文档地址
)

# 配置CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,  # 允许的源
    allow_credentials=True,  # 允许携带凭证
    allow_methods=["*"],  # 允许所有HTTP方法
    allow_headers=["*"],  # 允许所有请求头
)

# 添加全局异常处理中间件
app.middleware("http")(error_handler)


@app.get("/", tags=["根路径"])
async def root():
    """
    根路径接口
    
    返回API的基本信息
    
    Returns:
        JSONResponse: API基本信息
    """
    return success_response(
        data={
            "name": settings.APP_NAME,
            "version": settings.APP_VERSION,
            "docs": "/docs",
            "redoc": "/redoc"
        },
        message="欢迎使用AI小说创作工具后端API"
    )


@app.get("/health", tags=["健康检查"])
async def health_check():
    """
    健康检查接口
    
    用于检查服务是否正常运行
    
    Returns:
        JSONResponse: 健康状态
    """
    return success_response(
        data={"status": "healthy"},
        message="服务运行正常"
    )


# 注册路由
from app.routers import (
    projects_router,
    worldviews_router,
    scenes_router,
    characters_router,
    outlines_router,
    detailed_outlines_router,
    chapters_router,
    ai_router,
    inspirations_router,
    role_templates_router
)

# 注册所有API路由，使用/api/v1前缀
app.include_router(projects_router, prefix=settings.API_V1_PREFIX, tags=["小说项目"])
app.include_router(worldviews_router, prefix=settings.API_V1_PREFIX, tags=["世界观"])
app.include_router(scenes_router, prefix=settings.API_V1_PREFIX, tags=["场景"])
app.include_router(characters_router, prefix=settings.API_V1_PREFIX, tags=["角色"])
app.include_router(outlines_router, prefix=settings.API_V1_PREFIX, tags=["大纲"])
app.include_router(detailed_outlines_router, prefix=settings.API_V1_PREFIX, tags=["细纲"])
app.include_router(chapters_router, prefix=settings.API_V1_PREFIX, tags=["章节"])
app.include_router(ai_router, prefix=settings.API_V1_PREFIX, tags=["AI功能"])
app.include_router(inspirations_router, prefix=settings.API_V1_PREFIX, tags=["灵感"])
app.include_router(role_templates_router, prefix=settings.API_V1_PREFIX, tags=["角色模板"])


if __name__ == "__main__":
    import uvicorn
    
    # 开发服务器配置
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,  # 开发模式下启用热重载
        log_level="info"
    )