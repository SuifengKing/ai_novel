"""初始化数据库表结构

Revision ID: 001
Revises: 
Create Date: 2026-01-17

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # 创建小说项目表
    op.create_table(
        'novel_projects',
        sa.Column('id', sa.Integer(), nullable=False, comment='项目ID'),
        sa.Column('name', sa.String(length=255), nullable=False, comment='项目名称'),
        sa.Column('theme', sa.Text(), nullable=True, comment='主题设定'),
        sa.Column('genre', sa.String(length=100), nullable=True, comment='小说类型'),
        sa.Column('description', sa.Text(), nullable=True, comment='项目描述'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='更新时间'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='删除时间（软删除）'),
        sa.PrimaryKeyConstraint('id'),
        comment='小说项目表'
    )
    op.create_index('idx_novel_projects_deleted_at', 'novel_projects', ['deleted_at'])
    op.create_index('idx_novel_projects_created_at', 'novel_projects', ['created_at'])
    op.create_index('idx_novel_projects_updated_at', 'novel_projects', ['updated_at'])
    
    # 创建世界观表
    op.create_table(
        'worldviews',
        sa.Column('id', sa.Integer(), nullable=False, comment='世界观ID'),
        sa.Column('project_id', sa.Integer(), nullable=False, comment='关联的小说项目ID'),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1', comment='版本号'),
        sa.Column('era_background', sa.Text(), nullable=True, comment='时代背景'),
        sa.Column('geography', sa.Text(), nullable=True, comment='地理环境'),
        sa.Column('social_structure', sa.Text(), nullable=True, comment='社会结构'),
        sa.Column('culture_customs', sa.Text(), nullable=True, comment='文化风俗'),
        sa.Column('internal_rules', sa.Text(), nullable=True, comment='内部逻辑规则（修炼体系、魔法系统、科技水平等）'),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default='false', comment='是否为当前激活的世界观'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='更新时间'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='删除时间（软删除）'),
        sa.PrimaryKeyConstraint('id'),
        comment='世界观表'
    )
    op.create_index('idx_worldviews_project_id', 'worldviews', ['project_id'])
    op.create_index('idx_worldviews_is_active', 'worldviews', ['is_active'])
    op.create_index('idx_worldviews_deleted_at', 'worldviews', ['deleted_at'])
    op.create_index('idx_worldviews_created_at', 'worldviews', ['created_at'])
    
    # 创建场景库表
    op.create_table(
        'scenes',
        sa.Column('id', sa.Integer(), nullable=False, comment='场景ID'),
        sa.Column('project_id', sa.Integer(), nullable=False, comment='关联的小说项目ID'),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1', comment='版本号'),
        sa.Column('name', sa.String(length=255), nullable=False, comment='场景名称'),
        sa.Column('description', sa.Text(), nullable=True, comment='场景描述'),
        sa.Column('scene_type', sa.String(length=100), nullable=True, comment='场景类型（城市、宗门、战场、秘境等）'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='更新时间'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='删除时间（软删除）'),
        sa.PrimaryKeyConstraint('id'),
        comment='场景库表'
    )
    op.create_index('idx_scenes_project_id', 'scenes', ['project_id'])
    op.create_index('idx_scenes_scene_type', 'scenes', ['scene_type'])
    op.create_index('idx_scenes_deleted_at', 'scenes', ['deleted_at'])
    op.create_index('idx_scenes_created_at', 'scenes', ['created_at'])
    
    # 创建角色表
    op.create_table(
        'characters',
        sa.Column('id', sa.Integer(), nullable=False, comment='角色ID'),
        sa.Column('project_id', sa.Integer(), nullable=False, comment='关联的小说项目ID'),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1', comment='版本号'),
        sa.Column('name', sa.String(length=255), nullable=False, comment='角色姓名'),
        sa.Column('age', sa.Integer(), nullable=True, comment='年龄'),
        sa.Column('appearance', sa.Text(), nullable=True, comment='外貌描述'),
        sa.Column('personality', sa.Text(), nullable=True, comment='性格特征'),
        sa.Column('background_story', sa.Text(), nullable=True, comment='故事背景'),
        sa.Column('abilities', sa.Text(), nullable=True, comment='能力描述'),
        sa.Column('growth_arc', sa.Text(), nullable=True, comment='成长弧线'),
        sa.Column('relationships', sa.Text(), nullable=True, comment='人物关系网络（JSON格式）'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='更新时间'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='删除时间（软删除）'),
        sa.PrimaryKeyConstraint('id'),
        comment='角色表'
    )
    op.create_index('idx_characters_project_id', 'characters', ['project_id'])
    op.create_index('idx_characters_deleted_at', 'characters', ['deleted_at'])
    op.create_index('idx_characters_created_at', 'characters', ['created_at'])
    
    # 创建大纲表
    op.create_table(
        'outlines',
        sa.Column('id', sa.Integer(), nullable=False, comment='大纲ID'),
        sa.Column('project_id', sa.Integer(), nullable=False, comment='关联的小说项目ID'),
        sa.Column('content', sa.Text(), nullable=False, comment='大纲内容'),
        sa.Column('structure', sa.Text(), nullable=True, comment='大纲结构（JSON格式）'),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default='false', comment='是否为当前激活的大纲'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='更新时间'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='删除时间（软删除）'),
        sa.PrimaryKeyConstraint('id'),
        comment='大纲表'
    )
    op.create_index('idx_outlines_project_id', 'outlines', ['project_id'])
    op.create_index('idx_outlines_is_active', 'outlines', ['is_active'])
    op.create_index('idx_outlines_deleted_at', 'outlines', ['deleted_at'])
    op.create_index('idx_outlines_created_at', 'outlines', ['created_at'])
    
    # 创建细纲表
    op.create_table(
        'detailed_outlines',
        sa.Column('id', sa.Integer(), nullable=False, comment='细纲ID'),
        sa.Column('project_id', sa.Integer(), nullable=False, comment='关联的小说项目ID'),
        sa.Column('outline_id', sa.Integer(), nullable=True, comment='关联的大纲ID（可选）'),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1', comment='版本号'),
        sa.Column('chapter_number', sa.Integer(), nullable=False, comment='章节序号'),
        sa.Column('content', sa.Text(), nullable=False, comment='细纲内容'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='更新时间'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='删除时间（软删除）'),
        sa.PrimaryKeyConstraint('id'),
        comment='细纲表'
    )
    op.create_index('idx_detailed_outlines_project_id', 'detailed_outlines', ['project_id'])
    op.create_index('idx_detailed_outlines_outline_id', 'detailed_outlines', ['outline_id'])
    op.create_index('idx_detailed_outlines_chapter_number', 'detailed_outlines', ['chapter_number'])
    op.create_index('idx_detailed_outlines_deleted_at', 'detailed_outlines', ['deleted_at'])
    
    # 创建章节表
    op.create_table(
        'chapters',
        sa.Column('id', sa.Integer(), nullable=False, comment='章节ID'),
        sa.Column('project_id', sa.Integer(), nullable=False, comment='关联的小说项目ID'),
        sa.Column('outline_id', sa.Integer(), nullable=True, comment='关联的大纲ID（可选）'),
        sa.Column('detailed_outline_id', sa.Integer(), nullable=True, comment='关联的细纲ID（可选）'),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1', comment='版本号'),
        sa.Column('chapter_number', sa.Integer(), nullable=False, comment='章节序号'),
        sa.Column('title', sa.String(length=255), nullable=False, comment='章节标题'),
        sa.Column('content', sa.Text(), nullable=True, comment='章节内容'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='更新时间'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='删除时间（软删除）'),
        sa.PrimaryKeyConstraint('id'),
        comment='章节表'
    )
    op.create_index('idx_chapters_project_id', 'chapters', ['project_id'])
    op.create_index('idx_chapters_outline_id', 'chapters', ['outline_id'])
    op.create_index('idx_chapters_detailed_outline_id', 'chapters', ['detailed_outline_id'])
    op.create_index('idx_chapters_chapter_number', 'chapters', ['chapter_number'])
    op.create_index('idx_chapters_deleted_at', 'chapters', ['deleted_at'])
    
    # 创建AI API配置表
    op.create_table(
        'ai_api_configs',
        sa.Column('id', sa.Integer(), nullable=False, comment='配置ID'),
        sa.Column('provider_name', sa.String(length=100), nullable=False, comment='服务商名称（如openai、claude等）'),
        sa.Column('api_url', sa.String(length=500), nullable=False, comment='API URL'),
        sa.Column('api_key', sa.String(length=500), nullable=False, comment='API Key'),
        sa.Column('is_enabled', sa.Boolean(), nullable=False, server_default='true', comment='是否启用'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='更新时间'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='删除时间（软删除）'),
        sa.PrimaryKeyConstraint('id'),
        comment='AI API配置表'
    )
    op.create_index('idx_ai_api_configs_provider_name', 'ai_api_configs', ['provider_name'])
    op.create_index('idx_ai_api_configs_is_enabled', 'ai_api_configs', ['is_enabled'])
    op.create_index('idx_ai_api_configs_deleted_at', 'ai_api_configs', ['deleted_at'])
    
    # 创建AI对话模板表
    op.create_table(
        'ai_chat_templates',
        sa.Column('id', sa.Integer(), nullable=False, comment='模板ID'),
        sa.Column('name', sa.String(length=255), nullable=False, comment='模板名称（如作家、编辑、审稿人）'),
        sa.Column('role_setting', sa.Text(), nullable=True, comment='角色设定'),
        sa.Column('system_prompt', sa.Text(), nullable=True, comment='系统提示词'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='更新时间'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='删除时间（软删除）'),
        sa.PrimaryKeyConstraint('id'),
        comment='AI对话模板表'
    )
    op.create_index('idx_ai_chat_templates_name', 'ai_chat_templates', ['name'])
    op.create_index('idx_ai_chat_templates_deleted_at', 'ai_chat_templates', ['deleted_at'])
    
    # 创建AI对话会话表
    op.create_table(
        'ai_chat_sessions',
        sa.Column('id', sa.Integer(), nullable=False, comment='会话ID'),
        sa.Column('template_id', sa.Integer(), nullable=True, comment='使用的模板ID（可选）'),
        sa.Column('api_config_id', sa.Integer(), nullable=False, comment='使用的API配置ID'),
        sa.Column('session_name', sa.String(length=255), nullable=True, comment='会话名称'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='创建时间'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='更新时间'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='删除时间（软删除）'),
        sa.PrimaryKeyConstraint('id'),
        comment='AI对话会话表'
    )
    op.create_index('idx_ai_chat_sessions_template_id', 'ai_chat_sessions', ['template_id'])
    op.create_index('idx_ai_chat_sessions_api_config_id', 'ai_chat_sessions', ['api_config_id'])
    op.create_index('idx_ai_chat_sessions_deleted_at', 'ai_chat_sessions', ['deleted_at'])
    op.create_index('idx_ai_chat_sessions_created_at', 'ai_chat_sessions', ['created_at'])
    
    # 创建AI对话消息表
    op.create_table(
        'ai_chat_messages',
        sa.Column('id', sa.Integer(), nullable=False, comment='消息ID'),
        sa.Column('session_id', sa.Integer(), nullable=False, comment='会话ID'),
        sa.Column('role', sa.String(length=50), nullable=False, comment='角色（user、assistant、system）'),
        sa.Column('content', sa.Text(), nullable=False, comment='消息内容'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='创建时间'),
        sa.PrimaryKeyConstraint('id'),
        comment='AI对话消息表'
    )
    op.create_index('idx_ai_chat_messages_session_id', 'ai_chat_messages', ['session_id'])
    op.create_index('idx_ai_chat_messages_created_at', 'ai_chat_messages', ['created_at'])


def downgrade() -> None:
    # 按照依赖关系反向删除表
    op.drop_index('idx_ai_chat_messages_created_at', table_name='ai_chat_messages')
    op.drop_index('idx_ai_chat_messages_session_id', table_name='ai_chat_messages')
    op.drop_table('ai_chat_messages')
    
    op.drop_index('idx_ai_chat_sessions_created_at', table_name='ai_chat_sessions')
    op.drop_index('idx_ai_chat_sessions_deleted_at', table_name='ai_chat_sessions')
    op.drop_index('idx_ai_chat_sessions_api_config_id', table_name='ai_chat_sessions')
    op.drop_index('idx_ai_chat_sessions_template_id', table_name='ai_chat_sessions')
    op.drop_table('ai_chat_sessions')
    
    op.drop_index('idx_ai_chat_templates_deleted_at', table_name='ai_chat_templates')
    op.drop_index('idx_ai_chat_templates_name', table_name='ai_chat_templates')
    op.drop_table('ai_chat_templates')
    
    op.drop_index('idx_ai_api_configs_deleted_at', table_name='ai_api_configs')
    op.drop_index('idx_ai_api_configs_is_enabled', table_name='ai_api_configs')
    op.drop_index('idx_ai_api_configs_provider_name', table_name='ai_api_configs')
    op.drop_table('ai_api_configs')
    
    op.drop_index('idx_chapters_deleted_at', table_name='chapters')
    op.drop_index('idx_chapters_chapter_number', table_name='chapters')
    op.drop_index('idx_chapters_detailed_outline_id', table_name='chapters')
    op.drop_index('idx_chapters_outline_id', table_name='chapters')
    op.drop_index('idx_chapters_project_id', table_name='chapters')
    op.drop_table('chapters')
    
    op.drop_index('idx_detailed_outlines_deleted_at', table_name='detailed_outlines')
    op.drop_index('idx_detailed_outlines_chapter_number', table_name='detailed_outlines')
    op.drop_index('idx_detailed_outlines_outline_id', table_name='detailed_outlines')
    op.drop_index('idx_detailed_outlines_project_id', table_name='detailed_outlines')
    op.drop_table('detailed_outlines')
    
    op.drop_index('idx_outlines_created_at', table_name='outlines')
    op.drop_index('idx_outlines_deleted_at', table_name='outlines')
    op.drop_index('idx_outlines_is_active', table_name='outlines')
    op.drop_index('idx_outlines_project_id', table_name='outlines')
    op.drop_table('outlines')
    
    op.drop_index('idx_characters_created_at', table_name='characters')
    op.drop_index('idx_characters_deleted_at', table_name='characters')
    op.drop_index('idx_characters_project_id', table_name='characters')
    op.drop_table('characters')
    
    op.drop_index('idx_scenes_created_at', table_name='scenes')
    op.drop_index('idx_scenes_deleted_at', table_name='scenes')
    op.drop_index('idx_scenes_scene_type', table_name='scenes')
    op.drop_index('idx_scenes_project_id', table_name='scenes')
    op.drop_table('scenes')
    
    op.drop_index('idx_worldviews_created_at', table_name='worldviews')
    op.drop_index('idx_worldviews_deleted_at', table_name='worldviews')
    op.drop_index('idx_worldviews_is_active', table_name='worldviews')
    op.drop_index('idx_worldviews_project_id', table_name='worldviews')
    op.drop_table('worldviews')
    
    op.drop_index('idx_novel_projects_updated_at', table_name='novel_projects')
    op.drop_index('idx_novel_projects_created_at', table_name='novel_projects')
    op.drop_index('idx_novel_projects_deleted_at', table_name='novel_projects')
    op.drop_table('novel_projects')