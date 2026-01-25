"""
世界观模型
用于存储故事的世界观设定，包括时代背景、地理环境、社会结构等
支持版本管理，每次更新创建新版本
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, Index
from sqlalchemy.sql import func
from app.database import Base


class Worldview(Base):
    """
    世界观模型
    
    用于存储故事的世界观设定，包括时代背景、地理环境、社会结构等
    支持版本管理，每次更新创建新版本
    同一项目只能有一个激活的世界观（is_active=true）
    """
    
    __tablename__ = "worldviews"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="世界观ID")
    
    # 关联信息
    project_id = Column(Integer, nullable=False, comment="关联的小说项目ID")
    
    # 版本管理
    version = Column(Integer, nullable=False, default=1, comment="版本号")
    
    # 世界观内容
    era_background = Column(Text, comment="时代背景")
    geography = Column(Text, comment="地理环境")
    social_structure = Column(Text, comment="社会结构")
    culture_customs = Column(Text, comment="文化风俗")
    internal_rules = Column(Text, comment="内部逻辑规则（修炼体系、魔法系统、科技水平等）")
    others = Column(Text, comment="其他信息（用于AI结构化输出的额外内容）")
    
    # 激活状态
    is_active = Column(Boolean, nullable=False, default=False, comment="是否为当前激活的世界观")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")
    deleted_at = Column(DateTime(timezone=True), comment="删除时间（软删除）")
    
    # 索引
    __table_args__ = (
        Index('idx_worldviews_project_id', 'project_id'),
        Index('idx_worldviews_is_active', 'is_active'),
        Index('idx_worldviews_deleted_at', 'deleted_at'),
        Index('idx_worldviews_created_at', 'created_at'),
        {'comment': '世界观表'}
    )