# -*- coding: utf-8 -*-
"""Initial database schema

Revision ID: 001
Revises:
Create Date: 2026-01-25

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Create novel_projects table
    op.create_table(
        'novel_projects',
        sa.Column('id', sa.Integer(), nullable=False, comment='Project ID'),
        sa.Column('name', sa.String(length=255), nullable=False, comment='Project name'),
        sa.Column('theme', sa.Text(), nullable=True, comment='Theme setting'),
        sa.Column('genre', sa.String(length=100), nullable=True, comment='Novel genre'),
        sa.Column('description', sa.Text(), nullable=True, comment='Project description'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Creation time'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Update time'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='Deletion time (soft delete)'),
        sa.PrimaryKeyConstraint('id'),
        comment='Novel projects table'
    )
    op.create_index('idx_novel_projects_deleted_at', 'novel_projects', ['deleted_at'])
    op.create_index('idx_novel_projects_created_at', 'novel_projects', ['created_at'])
    op.create_index('idx_novel_projects_updated_at', 'novel_projects', ['updated_at'])
    
    # Create worldviews table
    op.create_table(
        'worldviews',
        sa.Column('id', sa.Integer(), nullable=False, comment='Worldview ID'),
        sa.Column('project_id', sa.Integer(), nullable=False, comment='Associated novel project ID'),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1', comment='Version number'),
        sa.Column('era_background', sa.Text(), nullable=True, comment='Era background'),
        sa.Column('geography', sa.Text(), nullable=True, comment='Geographical environment'),
        sa.Column('social_structure', sa.Text(), nullable=True, comment='Social structure'),
        sa.Column('culture_customs', sa.Text(), nullable=True, comment='Culture and customs'),
        sa.Column('internal_rules', sa.Text(), nullable=True, comment='Internal logic rules (cultivation system, magic system, tech level, etc.)'),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default='false', comment='Whether it is the currently active worldview'),
        sa.Column('others', sa.Text(), nullable=True, comment='Other information (for AI structured output additional content)'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Creation time'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Update time'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='Deletion time (soft delete)'),
        sa.PrimaryKeyConstraint('id'),
        comment='Worldviews table'
    )
    op.create_index('idx_worldviews_project_id', 'worldviews', ['project_id'])
    op.create_index('idx_worldviews_is_active', 'worldviews', ['is_active'])
    op.create_index('idx_worldviews_deleted_at', 'worldviews', ['deleted_at'])
    op.create_index('idx_worldviews_created_at', 'worldviews', ['created_at'])
    
    # Create scenes table
    op.create_table(
        'scenes',
        sa.Column('id', sa.Integer(), nullable=False, comment='Scene ID'),
        sa.Column('project_id', sa.Integer(), nullable=False, comment='Associated novel project ID'),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1', comment='Version number'),
        sa.Column('name', sa.String(length=255), nullable=False, comment='Scene name'),
        sa.Column('description', sa.Text(), nullable=True, comment='Scene description'),
        sa.Column('scene_type', sa.String(length=100), nullable=True, comment='Scene type (city, sect, battlefield, secret realm, etc.)'),
        sa.Column('others', sa.Text(), nullable=True, comment='Other information (for AI structured output additional content)'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Creation time'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Update time'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='Deletion time (soft delete)'),
        sa.PrimaryKeyConstraint('id'),
        comment='Scenes table'
    )
    op.create_index('idx_scenes_project_id', 'scenes', ['project_id'])
    op.create_index('idx_scenes_scene_type', 'scenes', ['scene_type'])
    op.create_index('idx_scenes_deleted_at', 'scenes', ['deleted_at'])
    op.create_index('idx_scenes_created_at', 'scenes', ['created_at'])
    
    # Create characters table
    op.create_table(
        'characters',
        sa.Column('id', sa.Integer(), nullable=False, comment='Character ID'),
        sa.Column('project_id', sa.Integer(), nullable=False, comment='Associated novel project ID'),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1', comment='Version number'),
        sa.Column('name', sa.String(length=255), nullable=False, comment='Character name'),
        sa.Column('age', sa.Integer(), nullable=True, comment='Age'),
        sa.Column('appearance', sa.Text(), nullable=True, comment='Appearance description'),
        sa.Column('personality', sa.Text(), nullable=True, comment='Personality traits'),
        sa.Column('background_story', sa.Text(), nullable=True, comment='Background story'),
        sa.Column('abilities', sa.Text(), nullable=True, comment='Abilities description'),
        sa.Column('growth_arc', sa.Text(), nullable=True, comment='Growth arc'),
        sa.Column('relationships', sa.Text(), nullable=True, comment='Character relationship network (JSON format)'),
        sa.Column('others', sa.Text(), nullable=True, comment='Other information (for AI structured output additional content)'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Creation time'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Update time'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='Deletion time (soft delete)'),
        sa.PrimaryKeyConstraint('id'),
        comment='Characters table'
    )
    op.create_index('idx_characters_project_id', 'characters', ['project_id'])
    op.create_index('idx_characters_deleted_at', 'characters', ['deleted_at'])
    op.create_index('idx_characters_created_at', 'characters', ['created_at'])
    
    # Create outlines table
    op.create_table(
        'outlines',
        sa.Column('id', sa.Integer(), nullable=False, comment='Outline ID'),
        sa.Column('project_id', sa.Integer(), nullable=False, comment='Associated novel project ID'),
        sa.Column('content', sa.Text(), nullable=False, comment='Outline content'),
        sa.Column('structure', sa.Text(), nullable=True, comment='Outline structure (JSON format)'),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default='false', comment='Whether it is the currently active outline'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Creation time'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Update time'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='Deletion time (soft delete)'),
        sa.PrimaryKeyConstraint('id'),
        comment='Outlines table'
    )
    op.create_index('idx_outlines_project_id', 'outlines', ['project_id'])
    op.create_index('idx_outlines_is_active', 'outlines', ['is_active'])
    op.create_index('idx_outlines_deleted_at', 'outlines', ['deleted_at'])
    op.create_index('idx_outlines_created_at', 'outlines', ['created_at'])
    
    # Create detailed_outlines table
    op.create_table(
        'detailed_outlines',
        sa.Column('id', sa.Integer(), nullable=False, comment='Detailed outline ID'),
        sa.Column('project_id', sa.Integer(), nullable=False, comment='Associated novel project ID'),
        sa.Column('outline_id', sa.Integer(), nullable=True, comment='Associated outline ID (optional)'),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1', comment='Version number'),
        sa.Column('chapter_number', sa.Integer(), nullable=True, comment='Chapter number (optional, as detailed outlines may generate multiple chapters at once)'),
        sa.Column('content', sa.Text(), nullable=False, comment='Detailed outline content'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Creation time'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Update time'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='Deletion time (soft delete)'),
        sa.PrimaryKeyConstraint('id'),
        comment='Detailed outlines table'
    )
    op.create_index('idx_detailed_outlines_project_id', 'detailed_outlines', ['project_id'])
    op.create_index('idx_detailed_outlines_outline_id', 'detailed_outlines', ['outline_id'])
    op.create_index('idx_detailed_outlines_chapter_number', 'detailed_outlines', ['chapter_number'])
    op.create_index('idx_detailed_outlines_deleted_at', 'detailed_outlines', ['deleted_at'])
    
    # Create chapters table
    op.create_table(
        'chapters',
        sa.Column('id', sa.Integer(), nullable=False, comment='Chapter ID'),
        sa.Column('project_id', sa.Integer(), nullable=False, comment='Associated novel project ID'),
        sa.Column('outline_id', sa.Integer(), nullable=True, comment='Associated outline ID (optional)'),
        sa.Column('detailed_outline_id', sa.Integer(), nullable=True, comment='Associated detailed outline ID (optional)'),
        sa.Column('version', sa.Integer(), nullable=False, server_default='1', comment='Version number'),
        sa.Column('chapter_number', sa.Integer(), nullable=False, comment='Chapter number'),
        sa.Column('title', sa.String(length=255), nullable=False, comment='Chapter title'),
        sa.Column('content', sa.Text(), nullable=True, comment='Chapter content'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Creation time'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Update time'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='Deletion time (soft delete)'),
        sa.PrimaryKeyConstraint('id'),
        comment='Chapters table'
    )
    op.create_index('idx_chapters_project_id', 'chapters', ['project_id'])
    op.create_index('idx_chapters_outline_id', 'chapters', ['outline_id'])
    op.create_index('idx_chapters_detailed_outline_id', 'chapters', ['detailed_outline_id'])
    op.create_index('idx_chapters_chapter_number', 'chapters', ['chapter_number'])
    op.create_index('idx_chapters_deleted_at', 'chapters', ['deleted_at'])
    
    # Create ai_api_configs table
    op.create_table(
        'ai_api_configs',
        sa.Column('id', sa.Integer(), nullable=False, comment='Configuration ID'),
        sa.Column('provider_name', sa.String(length=100), nullable=False, comment='Provider name (e.g., openai, claude)'),
        sa.Column('api_url', sa.String(length=500), nullable=False, comment='API URL'),
        sa.Column('api_key', sa.String(length=500), nullable=False, comment='API Key'),
        sa.Column('is_enabled', sa.Boolean(), nullable=False, server_default='true', comment='Whether enabled'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Creation time'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Update time'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='Deletion time (soft delete)'),
        sa.PrimaryKeyConstraint('id'),
        comment='AI API configurations table'
    )
    op.create_index('idx_ai_api_configs_provider_name', 'ai_api_configs', ['provider_name'])
    op.create_index('idx_ai_api_configs_is_enabled', 'ai_api_configs', ['is_enabled'])
    op.create_index('idx_ai_api_configs_deleted_at', 'ai_api_configs', ['deleted_at'])
    
    # Create ai_chat_templates table
    op.create_table(
        'ai_chat_templates',
        sa.Column('id', sa.Integer(), nullable=False, comment='Template ID'),
        sa.Column('name', sa.String(length=255), nullable=False, comment='Template name (e.g., writer, editor, reviewer)'),
        sa.Column('role_setting', sa.Text(), nullable=True, comment='Role setting'),
        sa.Column('system_prompt', sa.Text(), nullable=True, comment='System prompt'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Creation time'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Update time'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='Deletion time (soft delete)'),
        sa.PrimaryKeyConstraint('id'),
        comment='AI chat templates table'
    )
    op.create_index('idx_ai_chat_templates_name', 'ai_chat_templates', ['name'])
    op.create_index('idx_ai_chat_templates_deleted_at', 'ai_chat_templates', ['deleted_at'])
    
    # Create ai_chat_sessions table
    op.create_table(
        'ai_chat_sessions',
        sa.Column('id', sa.Integer(), nullable=False, comment='Session ID'),
        sa.Column('template_id', sa.Integer(), nullable=True, comment='Used template ID (optional)'),
        sa.Column('api_config_id', sa.Integer(), nullable=False, comment='Used API configuration ID'),
        sa.Column('session_name', sa.String(length=255), nullable=True, comment='Session name'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Creation time'),
        sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Update time'),
        sa.Column('deleted_at', sa.DateTime(timezone=True), nullable=True, comment='Deletion time (soft delete)'),
        sa.PrimaryKeyConstraint('id'),
        comment='AI chat sessions table'
    )
    op.create_index('idx_ai_chat_sessions_template_id', 'ai_chat_sessions', ['template_id'])
    op.create_index('idx_ai_chat_sessions_api_config_id', 'ai_chat_sessions', ['api_config_id'])
    op.create_index('idx_ai_chat_sessions_deleted_at', 'ai_chat_sessions', ['deleted_at'])
    op.create_index('idx_ai_chat_sessions_created_at', 'ai_chat_sessions', ['created_at'])
    
    # Create ai_chat_messages table
    op.create_table(
        'ai_chat_messages',
        sa.Column('id', sa.Integer(), nullable=False, comment='Message ID'),
        sa.Column('session_id', sa.Integer(), nullable=False, comment='Session ID'),
        sa.Column('role', sa.String(length=50), nullable=False, comment='Role (user, assistant, system)'),
        sa.Column('content', sa.Text(), nullable=False, comment='Message content'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Creation time'),
        sa.PrimaryKeyConstraint('id'),
        comment='AI chat messages table'
    )
    op.create_index('idx_ai_chat_messages_session_id', 'ai_chat_messages', ['session_id'])
    op.create_index('idx_ai_chat_messages_created_at', 'ai_chat_messages', ['created_at'])
    
    # Create ai_call_records table
    op.create_table(
        'ai_call_records',
        sa.Column('id', sa.Integer(), nullable=False, comment='Record ID'),
        sa.Column('api_config_id', sa.Integer(), nullable=False, comment='Used AI API configuration ID'),
        sa.Column('project_id', sa.Integer(), nullable=True, comment='Associated project ID (optional)'),
        sa.Column('call_type', sa.String(length=50), nullable=False, comment='Call type (chat-normal conversation, inspiration-inspiration generation, worldview-worldview generation, character-character generation, scene-scene generation, outline-outline generation, detailed_outline-detailed outline generation, chapter-chapter generation)'),
        sa.Column('model_name', sa.String(length=100), nullable=False, comment='Used model name'),
        sa.Column('user_input', sa.Text(), nullable=True, comment='User input content (original message or prompt)'),
        sa.Column('ai_response_raw', sa.Text(), nullable=True, comment='AI returned raw response content'),
        sa.Column('prompt_used', sa.Text(), nullable=True, comment='Actually used complete prompt'),
        sa.Column('status', sa.String(length=20), nullable=False, comment='Call status (success-success, failed-failed, timeout-timeout)'),
        sa.Column('error_message', sa.Text(), nullable=True, comment='Error message (if failed)'),
        sa.Column('prompt_tokens', sa.Integer(), nullable=True, comment='Number of tokens used in prompt'),
        sa.Column('completion_tokens', sa.Integer(), nullable=True, comment='Number of tokens used in completion'),
        sa.Column('total_tokens', sa.Integer(), nullable=True, comment='Total number of tokens used'),
        sa.Column('duration_ms', sa.Integer(), nullable=True, comment='Call duration in milliseconds'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True, comment='Creation time'),
        sa.PrimaryKeyConstraint('id'),
        comment='AI call records table'
    )
    op.create_index('idx_ai_call_records_api_config_id', 'ai_call_records', ['api_config_id'])
    op.create_index('idx_ai_call_records_project_id', 'ai_call_records', ['project_id'])
    op.create_index('idx_ai_call_records_call_type', 'ai_call_records', ['call_type'])
    op.create_index('idx_ai_call_records_created_at', 'ai_call_records', ['created_at'])
    op.create_index('idx_ai_call_records_status', 'ai_call_records', ['status'])


def downgrade() -> None:
    # Drop tables in reverse order of dependencies
    op.drop_index('idx_ai_call_records_status', table_name='ai_call_records')
    op.drop_index('idx_ai_call_records_created_at', table_name='ai_call_records')
    op.drop_index('idx_ai_call_records_call_type', table_name='ai_call_records')
    op.drop_index('idx_ai_call_records_project_id', table_name='ai_call_records')
    op.drop_index('idx_ai_call_records_api_config_id', table_name='ai_call_records')
    op.drop_table('ai_call_records')
    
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