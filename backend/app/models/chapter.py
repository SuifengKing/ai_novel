"""
章节模型
用于存储小说章节的具体内容，包括章节标题和正文
支持版本管理，每次更新创建新版本
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Index
from sqlalchemy.sql import func
from app.database import Base


class Chapter(Base):
    """
    章节模型
    
    用于存储小说章节的具体内容，包括章节标题和正文
    章节与小说项目、大纲、细纲关联
    支持版本管理，每次更新创建新版本
    """
    
    __tablename__ = "chapters"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="章节ID")
    
    # 关联信息
    project_id = Column(Integer, nullable=False, comment="关联的小说项目ID")
    outline_id = Column(Integer, comment="关联的大纲ID（可选）")
    detailed_outline_id = Column(Integer, comment="关联的细纲ID（可选）")
    
    # 版本管理
    version = Column(Integer, nullable=False, default=1, comment="版本号")
    
    # 章节内容
    chapter_number = Column(Integer, nullable=False, comment="章节序号")
    title = Column(String(255), nullable=False, comment="章节标题")
    content = Column(Text, comment="章节内容")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")
    deleted_at = Column(DateTime(timezone=True), comment="删除时间（软删除）")
    
    # 索引
    __table_args__ = (
        Index('idx_chapters_project_id', 'project_id'),
        Index('idx_chapters_outline_id', 'outline_id'),
        Index('idx_chapters_detailed_outline_id', 'detailed_outline_id'),
        Index('idx_chapters_chapter_number', 'chapter_number'),
        Index('idx_chapters_deleted_at', 'deleted_at'),
        {'comment': '章节表'}
    )