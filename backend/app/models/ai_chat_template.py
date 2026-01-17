"""
AI对话模板模型
用于存储预定义的AI对话模板，如作家、编辑、审稿人等
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Index
from sqlalchemy.sql import func
from app.database import Base


class AiChatTemplate(Base):
    """
    AI对话模板模型
    
    用于存储预定义的AI对话模板，如作家、编辑、审稿人等
    每个模板包含角色设定和系统提示词
    """
    
    __tablename__ = "ai_chat_templates"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="模板ID")
    
    # 模板信息
    name = Column(String(255), nullable=False, comment="模板名称（如作家、编辑、审稿人）")
    role_setting = Column(Text, comment="角色设定")
    system_prompt = Column(Text, comment="系统提示词")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")
    deleted_at = Column(DateTime(timezone=True), comment="删除时间（软删除）")
    
    # 索引
    __table_args__ = (
        Index('idx_ai_chat_templates_name', 'name'),
        Index('idx_ai_chat_templates_deleted_at', 'deleted_at'),
        {'comment': 'AI对话模板表'}
    )