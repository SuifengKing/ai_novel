# -*- coding: utf-8 -*-
"""Add inspirations table

Revision ID: 002
Revises: 001
Create Date: 2026-02-22

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision = '002'
down_revision = '001'
branch_labels = None
depends_on = None


def upgrade() -> None:
    """
    创建inspirations表
    
    用于存储用户生成和收藏的灵感内容
    支持关键词、风格、收藏状态等属性
    """
    # 创建inspirations表
    op.create_table(
        'inspirations',
        sa.Column('id', sa.Integer(), nullable=False, comment='灵感ID'),
        sa.Column('title', sa.String(length=255), nullable=False, comment='灵感标题'),
        sa.Column('content', sa.Text(), nullable=False, comment='灵感内容（Markdown格式）'),
        sa.Column('keywords', postgresql.JSONB(astext_type=sa.Text()), nullable=True, comment='关键词列表（JSON数组）'),
        sa.Column('style', sa.String(length=100), nullable=True, comment='风格（可选，支持预设或用户自定义）'),
        sa.Column('custom_prompt', sa.Text(), nullable=True, comment='自定义提示词'),
        sa.Column('api_config_id', sa.Integer(), nullable=True, comment='使用的AI配置ID'),
        sa.Column('model_name', sa.String(length=100), nullable=True, comment='使用的模型名称'),
        sa.Column('is_favorite', sa.Boolean(), nullable=False, server_default='false', comment='是否收藏'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False, comment='更新时间'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='删除时间（软删除）'),
        sa.PrimaryKeyConstraint('id'),
        comment='灵感表'
    )
    
    # 创建索引
    op.create_index('idx_inspirations_is_favorite', 'inspirations', ['is_favorite'])
    op.create_index('idx_inspirations_created_at', 'inspirations', ['created_at'])
    op.create_index('idx_inspirations_deleted_at', 'inspirations', ['deleted_at'])
    op.create_index('idx_inspirations_style', 'inspirations', ['style'])


def downgrade() -> None:
    """回滚：删除inspirations表"""
    op.drop_index('idx_inspirations_style', table_name='inspirations')
    op.drop_index('idx_inspirations_deleted_at', table_name='inspirations')
    op.drop_index('idx_inspirations_created_at', table_name='inspirations')
    op.drop_index('idx_inspirations_is_favorite', table_name='inspirations')
    op.drop_table('inspirations')
