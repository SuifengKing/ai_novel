# -*- coding: utf-8 -*-
"""
角色模板模型
用于存储AI生成器的角色定义模板，如网文主编、世界观架构师等
支持版本历史管理和系统模板保护
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, Index
from sqlalchemy.sql import func
from app.database import Base


class RoleTemplate(Base):
    """
    角色模板模型
    
    用于存储AI生成器的角色定义模板（系统提示词部分）
    与 AiChatTemplate 的区别：
    - AiChatTemplate：用于多轮对话场景，角色设定相对简单
    - RoleTemplate：用于生成器场景，包含详细的专业角色定义和行为规则
    
    核心功能：
    - 统一管理：所有生成器角色定义一处维护，修改立即生效
    - 版本历史：编辑时自动创建新版本，支持查看历史和回滚
    - 系统模板保护：系统预设模板禁止删除，可重置为默认值
    - 可配置化：用户可以选择不同风格的角色模板
    
    Attributes:
        id: 主键ID
        name: 模板名称（如：网文主编、世界观架构师）
        description: 模板描述，说明该角色的定位和适用场景
        system_prompt: 系统提示词内容（角色定义+行为规则）
        default_for: 默认用于哪个生成器（如：inspiration、worldview、character等）
        template_key: 模板标识键，同一组版本共享此键（如：inspiration-default）
        version: 版本号，自动递增
        is_current: 是否为当前使用版本（用于版本历史管理）
        is_system: 是否为系统预设模板（系统模板禁止删除）
        is_active: 是否启用
        metrics: 效果指标（JSON格式，如成功率、质量评分等）
        created_at: 创建时间
        updated_at: 更新时间
        deleted_at: 删除时间（软删除）
    """
    
    __tablename__ = "role_templates"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="模板ID")
    
    # 模板基本信息
    name = Column(String(255), nullable=False, comment="模板名称（如：网文主编、世界观架构师）")
    description = Column(Text, comment="模板描述，说明该角色的定位和适用场景")
    system_prompt = Column(Text, nullable=False, comment="系统提示词内容（角色定义+行为规则）")
    
    # 关联与版本
    default_for = Column(String(50), comment="默认用于哪个生成器（如：inspiration、worldview、character等）")
    template_key = Column(String(100), comment="模板标识键，同一组版本共享此键（如：inspiration-default）")
    version = Column(Integer, nullable=False, server_default="1", comment="版本号")
    
    # 状态标记
    is_current = Column(Boolean, nullable=False, server_default="true", comment="是否为当前使用版本")
    is_system = Column(Boolean, nullable=False, server_default="false", comment="是否为系统预设模板")
    is_active = Column(Boolean, nullable=False, server_default="true", comment="是否启用")
    
    # 效果指标（JSON格式存储）
    metrics = Column(Text, comment="效果指标（JSON格式，如成功率、质量评分等）")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), comment="更新时间")
    deleted_at = Column(DateTime(timezone=True), comment="删除时间（软删除）")
    
    # 索引
    __table_args__ = (
        Index('idx_role_templates_name', 'name'),
        Index('idx_role_templates_default_for', 'default_for'),
        Index('idx_role_templates_template_key', 'template_key'),
        Index('idx_role_templates_is_current', 'is_current'),
        Index('idx_role_templates_is_system', 'is_system'),
        Index('idx_role_templates_is_active', 'is_active'),
        Index('idx_role_templates_deleted_at', 'deleted_at'),
        {'comment': '角色模板表'}
    )
    
    def __repr__(self):
        return f"<RoleTemplate(id={self.id}, name='{self.name}', template_key='{self.template_key}', version={self.version}, is_current={self.is_current})>"
