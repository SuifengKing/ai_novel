"""
Alembic环境配置文件
用于配置数据库迁移环境
"""

from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context

# 导入应用配置和数据库基类
import sys
import os

# 将backend目录添加到Python路径
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.config import settings
from app.database import Base

# 导入所有模型，确保Alembic能够检测到它们
# 注意：这些导入将在模型创建后添加
# from app.models import novel_project, worldview, scene, character, outline, detailed_outline, chapter
# from app.models import ai_api_config, ai_chat_template, ai_chat_session, ai_chat_message

# Alembic配置对象
config = context.config

# 设置数据库连接URL
config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)

# 解析配置文件
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# 设置目标元数据
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """
    在离线模式下运行迁移
    
    生成SQL脚本而不连接到数据库
    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """
    在在线模式下运行迁移
    
    连接到数据库并执行迁移
    """
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


# 根据上下文决定运行模式
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()