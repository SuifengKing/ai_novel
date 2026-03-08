# -*- coding: utf-8 -*-
"""Add role_templates table

Revision ID: 003
Revises: 002
Create Date: 2026-03-08

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '003'
down_revision = '002'
branch_labels = None
depends_on = None


def upgrade() -> None:
    """
    创建role_templates表
    
    用于存储AI生成器的角色定义模板
    包含角色名称、描述、系统提示词、版本管理等属性
    """
    # 创建role_templates表
    op.create_table(
        'role_templates',
        sa.Column('id', sa.Integer(), nullable=False, comment='模板ID'),
        sa.Column('name', sa.String(length=255), nullable=False, comment='模板名称（如：网文主编、世界观架构师）'),
        sa.Column('description', sa.Text(), nullable=True, comment='模板描述，说明该角色的定位和适用场景'),
        sa.Column('system_prompt', sa.Text(), nullable=False, comment='系统提示词内容（角色定义+行为规则）'),
        sa.Column('default_for', sa.String(length=50), nullable=True, comment='默认用于哪个生成器（如：inspiration、worldview、character等）'),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1', comment='版本号'),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default='true', comment='是否启用'),
        sa.Column('metrics', sa.Text(), nullable=True, comment='效果指标（JSON格式，如成功率、质量评分等）'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='更新时间'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='删除时间（软删除）'),
        sa.PrimaryKeyConstraint('id'),
        comment='角色模板表'
    )
    
    # 创建索引
    op.create_index('idx_role_templates_name', 'role_templates', ['name'])
    op.create_index('idx_role_templates_default_for', 'role_templates', ['default_for'])
    op.create_index('idx_role_templates_is_active', 'role_templates', ['is_active'])
    op.create_index('idx_role_templates_deleted_at', 'role_templates', ['deleted_at'])


def downgrade() -> None:
    """回滚：删除role_templates表"""
    op.drop_index('idx_role_templates_deleted_at', table_name='role_templates')
    op.drop_index('idx_role_templates_is_active', table_name='role_templates')
    op.drop_index('idx_role_templates_default_for', table_name='role_templates')
    op.drop_index('idx_role_templates_name', table_name='role_templates')
    op.drop_table('role_templates')
