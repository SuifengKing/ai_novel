"""
角色模型
用于存储故事中角色的详细信息，包括姓名、年龄、外貌、性格、背景等
支持版本管理，每次更新创建新版本
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Index
from sqlalchemy.sql import func
from app.database import Base
import json


class Character(Base):
    """
    角色模型
    
    用于存储故事中角色的详细信息，包括姓名、年龄、外貌、性格、背景等
    支持版本管理，每次更新创建新版本
    人物关系网络以JSON格式存储在relationships字段中
    """
    
    __tablename__ = "characters"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="角色ID")
    
    # 关联信息
    project_id = Column(Integer, nullable=False, comment="关联的小说项目ID")
    
    # 版本管理
    version = Column(Integer, nullable=False, default=1, comment="版本号")
    
    # 角色基本信息
    name = Column(String(255), nullable=False, comment="角色姓名")
    age = Column(Integer, comment="年龄")
    
    # 角色详细信息
    appearance = Column(Text, comment="外貌描述")
    personality = Column(Text, comment="性格特征")
    background_story = Column(Text, comment="故事背景")
    abilities = Column(Text, comment="能力描述")
    growth_arc = Column(Text, comment="成长弧线")
    
    # 人物关系网络（JSON格式）
    relationships = Column(Text, comment="人物关系网络（JSON格式）")
    others = Column(Text, comment="其他信息（用于AI结构化输出的额外内容）")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")
    deleted_at = Column(DateTime(timezone=True), comment="删除时间（软删除）")
    
    # 索引
    __table_args__ = (
        Index('idx_characters_project_id', 'project_id'),
        Index('idx_characters_deleted_at', 'deleted_at'),
        Index('idx_characters_created_at', 'created_at'),
        {'comment': '角色表'}
    )
    
    @property
    def relationships_dict(self):
        """
        获取人物关系网络的字典格式
        
        Returns:
            dict: 人物关系网络字典，如果为空则返回None
        """
        if self.relationships:
            try:
                return json.loads(self.relationships)
            except json.JSONDecodeError:
                return None
        return None