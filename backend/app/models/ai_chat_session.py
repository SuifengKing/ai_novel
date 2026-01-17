"""
AI对话会话模型
用于存储AI对话会话信息，支持多轮对话
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Index
from sqlalchemy.sql import func
from app.database import Base


class AiChatSession(Base):
    """
    AI对话会话模型
    
    用于存储AI对话会话信息，支持多轮对话
    每个会话可以关联一个对话模板和一个API配置
    模型选择通过参数动态传递，不存储在表中
    """
    
    __tablename__ = "ai_chat_sessions"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="会话ID")
    
    # 关联信息
    template_id = Column(Integer, comment="使用的模板ID（可选）")
    api_config_id = Column(Integer, nullable=False, comment="使用的API配置ID")
    
    # 会话信息
    session_name = Column(String(255), comment="会话名称")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")
    deleted_at = Column(DateTime(timezone=True), comment="删除时间（软删除）")
    
    # 索引
    __table_args__ = (
        Index('idx_ai_chat_sessions_template_id', 'template_id'),
        Index('idx_ai_chat_sessions_api_config_id', 'api_config_id'),
        Index('idx_ai_chat_sessions_deleted_at', 'deleted_at'),
        Index('idx_ai_chat_sessions_created_at', 'created_at'),
        {'comment': 'AI对话会话表'}
    )