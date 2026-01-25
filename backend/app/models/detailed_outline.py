"""
细纲模型
用于存储小说每一章的详细细纲，精确到每一章的情节安排
支持版本管理，每次更新创建新版本
"""

from sqlalchemy import Column, Integer, Text, DateTime, Index
from sqlalchemy.sql import func
from app.database import Base


class DetailedOutline(Base):
    """
    细纲模型
    
    用于存储小说每一章的详细细纲，精确到每一章的情节安排
    细纲是更详细的章节安排，与小说项目和大纲关联
    支持版本管理，每次更新创建新版本
    """
    
    __tablename__ = "detailed_outlines"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="细纲ID")
    
    # 关联信息
    project_id = Column(Integer, nullable=False, comment="关联的小说项目ID")
    outline_id = Column(Integer, comment="关联的大纲ID（可选）")
    
    # 版本管理
    version = Column(Integer, nullable=False, default=1, comment="版本号")
    
    # 细纲内容
    chapter_number = Column(Integer, nullable=True, comment="章节序号（可选，因为细纲可能一次性生成多个章节）")
    content = Column(Text, nullable=False, comment="细纲内容")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")
    deleted_at = Column(DateTime(timezone=True), comment="删除时间（软删除）")
    
    # 索引
    __table_args__ = (
        Index('idx_detailed_outlines_project_id', 'project_id'),
        Index('idx_detailed_outlines_outline_id', 'outline_id'),
        Index('idx_detailed_outlines_chapter_number', 'chapter_number'),
        Index('idx_detailed_outlines_deleted_at', 'deleted_at'),
        {'comment': '细纲表'}
    )