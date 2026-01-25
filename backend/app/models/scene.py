"""
场景模型
用于存储故事中的重要场景，如城市、宗门、战场、秘境等
支持版本管理，每次更新创建新版本
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Index
from sqlalchemy.sql import func
from app.database import Base


class Scene(Base):
    """
    场景模型
    
    用于存储故事中的重要场景，如城市、宗门、战场、秘境等
    支持版本管理，每次更新创建新版本
    """
    
    __tablename__ = "scenes"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="场景ID")
    
    # 关联信息
    project_id = Column(Integer, nullable=False, comment="关联的小说项目ID")
    
    # 版本管理
    version = Column(Integer, nullable=False, default=1, comment="版本号")
    
    # 场景信息
    name = Column(String(255), nullable=False, comment="场景名称")
    description = Column(Text, comment="场景描述")
    scene_type = Column(String(100), comment="场景类型（城市、宗门、战场、秘境等）")
    others = Column(Text, comment="其他信息（用于AI结构化输出的额外内容）")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")
    deleted_at = Column(DateTime(timezone=True), comment="删除时间（软删除）")
    
    # 索引
    __table_args__ = (
        Index('idx_scenes_project_id', 'project_id'),
        Index('idx_scenes_scene_type', 'scene_type'),
        Index('idx_scenes_deleted_at', 'deleted_at'),
        Index('idx_scenes_created_at', 'created_at'),
        {'comment': '场景库表'}
    )