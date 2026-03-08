# -*- coding: utf-8 -*-
"""Add version history fields to role_templates

Revision ID: 004
Revises: 003
Create Date: 2026-03-08

新增字段：
- template_key: 模板标识键，同一组版本共享
- is_current: 是否为当前使用版本
- is_system: 是否为系统预设模板

用于实现：
- 版本历史管理：编辑时创建新版本，支持回滚
- 系统模板保护：系统模板禁止删除，可重置
"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '004'
down_revision = '003'
branch_labels = None
depends_on = None


def upgrade() -> None:
    """
    升级：添加版本历史相关字段
    
    步骤：
    1. 添加 template_key 字段
    2. 添加 is_current 字段
    3. 添加 is_system 字段
    4. 创建新索引
    5. 更新现有数据：设置默认值
    """
    # 1. 添加 template_key 字段
    op.add_column(
        'role_templates',
        sa.Column(
            'template_key',
            sa.String(length=100),
            nullable=True,
            comment='模板标识键，同一组版本共享此键（如：inspiration-default）'
        )
    )
    
    # 2. 添加 is_current 字段
    op.add_column(
        'role_templates',
        sa.Column(
            'is_current',
            sa.Boolean(),
            nullable=False,
            server_default='true',
            comment='是否为当前使用版本'
        )
    )
    
    # 3. 添加 is_system 字段
    op.add_column(
        'role_templates',
        sa.Column(
            'is_system',
            sa.Boolean(),
            nullable=False,
            server_default='false',
            comment='是否为系统预设模板'
        )
    )
    
    # 4. 创建新索引
    op.create_index('idx_role_templates_template_key', 'role_templates', ['template_key'])
    op.create_index('idx_role_templates_is_current', 'role_templates', ['is_current'])
    op.create_index('idx_role_templates_is_system', 'role_templates', ['is_system'])
    
    # 5. 更新现有数据
    # 为现有记录设置 template_key（基于 default_for 字段生成）
    # 格式：{default_for}-default，如 inspiration-default
    # 如果 default_for 为空，则使用 'custom-{id}'
    op.execute("""
        UPDATE role_templates 
        SET template_key = CASE 
            WHEN default_for IS NOT NULL AND default_for != '' 
            THEN default_for || '-default'
            ELSE 'custom-' || id
        END,
        is_current = true,
        is_system = false
        WHERE deleted_at IS NULL
    """)
    
    # 标记系统预设模板（基于名称匹配）
    system_template_names = [
        '网文主编', '世界观架构师', '角色设计师', 
        '场景架构师', '剧情策划师', '细纲师', '网文作家'
    ]
    for name in system_template_names:
        op.execute(f"""
            UPDATE role_templates 
            SET is_system = true 
            WHERE name = '{name}' AND deleted_at IS NULL
        """)


def downgrade() -> None:
    """
    回滚：移除版本历史相关字段
    """
    # 删除索引
    op.drop_index('idx_role_templates_is_system', table_name='role_templates')
    op.drop_index('idx_role_templates_is_current', table_name='role_templates')
    op.drop_index('idx_role_templates_template_key', table_name='role_templates')
    
    # 删除字段
    op.drop_column('role_templates', 'is_system')
    op.drop_column('role_templates', 'is_current')
    op.drop_column('role_templates', 'template_key')
