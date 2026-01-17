"""
大纲模型
用于存储小说的大纲内容，包括大纲文本和结构化数据
支持激活状态管理，同一项目只能有一个激活的大纲
"""

from sqlalchemy import Column, Integer, Text, DateTime, Boolean, Index
from sqlalchemy.sql import func
from app.database import Base
import json


class Outline(Base):
    """
    大纲模型
    
    用于存储小说的大纲内容，包括大纲文本和结构化数据
    大纲是故事的整体结构和主要情节规划，描述故事的开端、发展、高潮、结局等核心情节
    支持激活状态管理，同一项目只能有一个激活的大纲（is_active=true）
    """
    
    __tablename__ = "outlines"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="大纲ID")
    
    # 关联信息
    project_id = Column(Integer, nullable=False, comment="关联的小说项目ID")
    
    # 大纲内容
    content = Column(Text, nullable=False, comment="大纲内容")
    structure = Column(Text, comment="大纲结构（JSON格式）")
    
    # 激活状态
    is_active = Column(Boolean, nullable=False, default=False, comment="是否为当前激活的大纲")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")
    deleted_at = Column(DateTime(timezone=True), comment="删除时间（软删除）")
    
    # 索引
    __table_args__ = (
        Index('idx_outlines_project_id', 'project_id'),
        Index('idx_outlines_is_active', 'is_active'),
        Index('idx_outlines_deleted_at', 'deleted_at'),
        Index('idx_outlines_created_at', 'created_at'),
        {'comment': '大纲表'}
    )
    
    @property
    def structure_dict(self):
        """
        获取大纲结构的字典格式
        
        Returns:
            dict: 大纲结构字典，如果为空则返回None
        """
        if self.structure:
            try:
                return json.loads(self.structure)
            except json.JSONDecodeError:
                return None
        return None