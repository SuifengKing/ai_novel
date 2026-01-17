"""
AI API配置模型
用于存储不同AI服务商的API配置信息
支持OpenAI格式兼容的API接口
"""

from sqlalchemy import Column, Integer, String, DateTime, Boolean, Index
from sqlalchemy.sql import func
from app.database import Base


class AiApiConfig(Base):
    """
    AI API配置模型
    
    用于存储不同AI服务商的API配置信息
    支持OpenAI格式兼容的API接口
    模型列表通过调用AI服务商的API动态获取，不在配置中存储
    """
    
    __tablename__ = "ai_api_configs"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="配置ID")
    
    # API配置信息
    provider_name = Column(String(100), nullable=False, comment="服务商名称（如openai、claude等）")
    api_url = Column(String(500), nullable=False, comment="API URL")
    api_key = Column(String(500), nullable=False, comment="API Key")
    is_enabled = Column(Boolean, nullable=False, default=True, comment="是否启用")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")
    deleted_at = Column(DateTime(timezone=True), comment="删除时间（软删除）")
    
    # 索引
    __table_args__ = (
        Index('idx_ai_api_configs_provider_name', 'provider_name'),
        Index('idx_ai_api_configs_is_enabled', 'is_enabled'),
        Index('idx_ai_api_configs_deleted_at', 'deleted_at'),
        {'comment': 'AI API配置表'}
    )