"""
灵感模型
用于存储用户生成和收藏的灵感内容
支持关键词、风格、收藏状态等属性
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, Index
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from app.database import Base


class Inspiration(Base):
    """
    灵感模型
    
    用于存储用户生成和收藏的灵感内容
    支持关键词、风格、收藏状态等属性
    风格字段为可选，支持预设风格或用户自定义输入
    """
    
    __tablename__ = "inspirations"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="灵感ID")
    
    # 基本信息
    title = Column(String(255), nullable=False, comment="灵感标题")
    content = Column(Text, nullable=False, comment="灵感内容（Markdown格式）")
    keywords = Column(JSONB, comment="关键词列表（JSON数组）")
    style = Column(String(100), comment="风格（可选，支持预设或用户自定义）")
    custom_prompt = Column(Text, comment="自定义提示词")
    
    # AI配置信息
    api_config_id = Column(Integer, comment="使用的AI配置ID")
    model_name = Column(String(100), comment="使用的模型名称")
    
    # 状态
    is_favorite = Column(Boolean, nullable=False, default=False, comment="是否收藏")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")
    deleted_at = Column(DateTime(timezone=True), comment="删除时间（软删除）")
    
    # 索引
    __table_args__ = (
        Index('idx_inspirations_is_favorite', 'is_favorite'),
        Index('idx_inspirations_created_at', 'created_at'),
        Index('idx_inspirations_deleted_at', 'deleted_at'),
        Index('idx_inspirations_style', 'style'),
        {'comment': '灵感表'}
    )
