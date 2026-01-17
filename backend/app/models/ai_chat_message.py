"""
AI对话消息模型
用于存储AI对话会话中的消息记录
支持user、assistant、system三种角色
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Index
from sqlalchemy.sql import func
from app.database import Base


class AiChatMessage(Base):
    """
    AI对话消息模型
    
    用于存储AI对话会话中的消息记录
    支持user、assistant、system三种角色
    消息按创建时间排序，用于多轮对话的上下文管理
    """
    
    __tablename__ = "ai_chat_messages"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="消息ID")
    
    # 关联信息
    session_id = Column(Integer, nullable=False, comment="会话ID")
    
    # 消息内容
    role = Column(String(50), nullable=False, comment="角色（user、assistant、system）")
    content = Column(Text, nullable=False, comment="消息内容")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    
    # 索引
    __table_args__ = (
        Index('idx_ai_chat_messages_session_id', 'session_id'),
        Index('idx_ai_chat_messages_created_at', 'created_at'),
        {'comment': 'AI对话消息表'}
    )