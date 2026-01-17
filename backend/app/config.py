"""
应用配置管理模块
负责从环境变量加载配置信息
"""

from pydantic_settings import BaseSettings
from typing import List, Any
from pydantic import Field


class Settings(BaseSettings):
    """
    应用配置类
    
    使用Pydantic BaseSettings从环境变量加载配置
    支持类型验证和默认值
    """
    
    # 应用基本信息
    APP_NAME: str = "AI小说创作工具后端"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # 数据库配置
    DATABASE_URL: str = "postgresql://postgres:password@localhost:5432/ai_novel"
    
    # API配置
    API_V1_PREFIX: str = "/api/v1"
    
    # CORS配置（使用字符串类型）
    CORS_ORIGINS: str = Field(default="http://localhost:3000,http://localhost:8000", description="CORS允许的来源，逗号分隔")
    
    @property
    def cors_origins_list(self) -> List[str]:
        """
        获取CORS来源列表
        
        Returns:
            List[str]: CORS来源列表
        """
        if isinstance(self.CORS_ORIGINS, str):
            return [origin.strip() for origin in self.CORS_ORIGINS.split(',')]
        return ["http://localhost:3000", "http://localhost:8000"]
    
    class Config:
        """Pydantic配置"""
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True


# 创建全局配置实例
settings = Settings()