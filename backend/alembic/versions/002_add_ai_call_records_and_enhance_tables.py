"""新增AI调用记录表并增强现有表

Revision ID: 002
Revises: 001
Create Date: 2026-01-24

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '002'
down_revision = '001'
branch_labels = None
depends_on = None


def upgrade() -> None:
    # ==================== 新增AI调用记录表 ====================
    op.create_table(
        'ai_call_records',
        sa.Column('id', sa.Integer(), nullable=False, comment='记录ID'),
        sa.Column('api_config_id', sa.Integer(), nullable=False, comment='使用的AI API配置ID'),
        sa.Column('project_id', sa.Integer(), nullable=True, comment='关联的项目ID（可选）'),
        sa.Column('call_type', sa.String(length=50), nullable=False, comment='调用类型（chat-普通对话、inspiration-灵感生成、worldview-世界观生成、character-角色生成、scene-场景生成、outline-大纲生成、detailed_outline-细纲生成、chapter-章节生成）'),
        sa.Column('model_name', sa.String(length=100), nullable=False, comment='使用的模型名称'),
        sa.Column('user_input', sa.Text(), nullable=True, comment='用户输入内容（原始消息或提示词）'),
        sa.Column('ai_response_raw', sa.Text(), nullable=True, comment='AI返回的原始响应内容'),
        sa.Column('prompt_used', sa.Text(), nullable=True, comment='实际使用的完整提示词'),
        sa.Column('status', sa.String(length=20), nullable=False, comment='调用状态（success-成功、failed-失败、timeout-超时）'),
        sa.Column('error_message', sa.Text(), nullable=True, comment='错误信息（如果失败）'),
        sa.Column('prompt_tokens', sa.Integer(), nullable=True, comment='提示词使用的token数量'),
        sa.Column('completion_tokens', sa.Integer(), nullable=True, comment='完成内容使用的token数量'),
        sa.Column('total_tokens', sa.Integer(), nullable=True, comment='总共使用的token数量'),
        sa.Column('duration_ms', sa.Integer(), nullable=True, comment='调用耗时（毫秒）'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='创建时间'),
        sa.PrimaryKeyConstraint('id'),
        comment='AI调用记录表'
    )
    op.create_index('idx_ai_call_records_api_config_id', 'ai_call_records', ['api_config_id'])
    op.create_index('idx_ai_call_records_project_id', 'ai_call_records', ['project_id'])
    op.create_index('idx_ai_call_records_call_type', 'ai_call_records', ['call_type'])
    op.create_index('idx_ai_call_records_created_at', 'ai_call_records', ['created_at'])
    op.create_index('idx_ai_call_records_status', 'ai_call_records', ['status'])

    # ==================== 修改worldviews表，添加others字段 ====================
    op.add_column('worldviews', sa.Column('others', sa.Text(), nullable=True, comment='其他信息（用于AI结构化输出的额外内容）'))

    # ==================== 修改characters表，添加others字段 ====================
    op.add_column('characters', sa.Column('others', sa.Text(), nullable=True, comment='其他信息（用于AI结构化输出的额外内容）'))

    # ==================== 修改scenes表，添加others字段 ====================
    op.add_column('scenes', sa.Column('others', sa.Text(), nullable=True, comment='其他信息（用于AI结构化输出的额外内容）'))

    # ==================== 修改detailed_outlines表，将chapter_number改为可选 ====================
    op.alter_column('detailed_outlines', 'chapter_number', nullable=True, comment='章节序号（可选，因为细纲可能一次性生成多个章节）')


def downgrade() -> None:
    # ==================== 回滚detailed_outlines表变更 ====================
    op.alter_column('detailed_outlines', 'chapter_number', nullable=False, comment='章节序号')

    # ==================== 回滚scenes表变更 ====================
    op.drop_column('scenes', 'others')

    # ==================== 回滚characters表变更 ====================
    op.drop_column('characters', 'others')

    # ==================== 回滚worldviews表变更 ====================
    op.drop_column('worldviews', 'others')

    # ==================== 删除AI调用记录表 ====================
    op.drop_index('idx_ai_call_records_status', table_name='ai_call_records')
    op.drop_index('idx_ai_call_records_created_at', table_name='ai_call_records')
    op.drop_index('idx_ai_call_records_call_type', table_name='ai_call_records')
    op.drop_index('idx_ai_call_records_project_id', table_name='ai_call_records')
    op.drop_index('idx_ai_call_records_api_config_id', table_name='ai_call_records')
    op.drop_table('ai_call_records')