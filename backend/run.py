"""
项目启动脚本
用于快速启动AI小说创作工具后端服务
"""

import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.main import app

if __name__ == "__main__":
    import uvicorn
    from app.config import settings
    
    print(f"正在启动 {settings.APP_NAME} v{settings.APP_VERSION}...")
    print(f"API文档地址: http://localhost:8000/docs")
    print(f"ReDoc地址: http://localhost:8000/redoc")
    print("=" * 60)
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level="info"
    )