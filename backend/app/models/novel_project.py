"""
小说项目模型
用于存储小说项目的基本信息，包括项目名称、主题、类型等
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Index
from sqlalchemy.sql import func
from app.database import Base


class NovelProject(Base):
    """
    小说项目模型
    
    用于存储小说项目的基本信息，包括项目名称、主题、类型等
    支持软删除功能，通过deleted_at字段标记删除状态
    """
    
    __tablename__ = "novel_projects"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="项目ID")
    
    # 基本信息
    name = Column(String(255), nullable=False, comment="项目名称")
    theme = Column(Text, comment="主题设定")
    genre = Column(String(100), comment="小说类型")
    description = Column(Text, comment="项目描述")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")
    deleted_at = Column(DateTime(timezone=True), comment="删除时间（软删除）")
    
    # 索引
    __table_args__ = (
        Index('idx_novel_projects_deleted_at', 'deleted_at'),
        Index('idx_novel_projects_created_at', 'created_at'),
        Index('idx_novel_projects_updated_at', 'updated_at'),
        {'comment': '小说项目表'}
    )