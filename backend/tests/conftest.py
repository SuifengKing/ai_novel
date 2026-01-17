"""
pytest配置文件
提供测试所需的fixtures和配置
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from app.main import app
from app.database import Base, get_db

# 导入所有模型，确保Base.metadata包含所有表的定义
from app.models.novel_project import NovelProject
from app.models.worldview import Worldview
from app.models.scene import Scene
from app.models.character import Character
from app.models.outline import Outline
from app.models.detailed_outline import DetailedOutline
from app.models.chapter import Chapter
from app.models.ai_api_config import AiApiConfig
from app.models.ai_chat_template import AiChatTemplate
from app.models.ai_chat_session import AiChatSession
from app.models.ai_chat_message import AiChatMessage

# 创建测试数据库引擎（使用PostgreSQL）
TEST_DATABASE_URL = "postgresql://postgres:suifeng@localhost:5432/ai_novel"

test_engine = create_engine(
    TEST_DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600
)

# 创建测试会话工厂
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


@pytest.fixture(scope="function")
def db_session():
    """
    数据库会话fixture

    为每个测试函数创建一个独立的数据库会话
    测试结束后自动回滚，确保测试之间互不影响

    Yields:
        Session: 测试数据库会话
    """
    # 打印所有表名
    print(f"Base.metadata中的表: {list(Base.metadata.tables.keys())}")

    # 创建所有表
    Base.metadata.create_all(bind=test_engine)

    # 验证表是否创建成功
    print(f"创建表后的表: {list(Base.metadata.tables.keys())}")

    # 检查数据库中的表
    from sqlalchemy import inspect
    inspector = inspect(test_engine)
    print(f"数据库中的表: {inspector.get_table_names()}")

    # 创建会话
    session = TestingSessionLocal()

    # 清理所有表中的数据
    try:
        session.execute(Base.metadata.tables['novel_projects'].delete())
        session.execute(Base.metadata.tables['worldviews'].delete())
        session.execute(Base.metadata.tables['scenes'].delete())
        session.execute(Base.metadata.tables['characters'].delete())
        session.execute(Base.metadata.tables['outlines'].delete())
        session.execute(Base.metadata.tables['detailed_outlines'].delete())
        session.execute(Base.metadata.tables['chapters'].delete())
        session.execute(Base.metadata.tables['ai_api_configs'].delete())
        session.execute(Base.metadata.tables['ai_chat_templates'].delete())
        session.execute(Base.metadata.tables['ai_chat_sessions'].delete())
        session.execute(Base.metadata.tables['ai_chat_messages'].delete())
        session.commit()
    except Exception as e:
        session.rollback()
        print(f"清理数据时出错: {e}")

    try:
        yield session
        session.rollback()
    finally:
        session.close()


@pytest.fixture(scope="function")
def client(db_session: Session):
    """
    测试客户端fixture
    
    创建FastAPI测试客户端，使用测试数据库会话
    
    Args:
        db_session: 数据库会话fixture
        
    Yields:
        TestClient: FastAPI测试客户端
    """
    def override_get_db():
        """
        覆盖默认的get_db依赖
        使用测试数据库会话
        """
        try:
            yield db_session
        finally:
            pass
    
    # 覆盖get_db依赖
    app.dependency_overrides[get_db] = override_get_db
    
    # 创建测试客户端
    with TestClient(app) as test_client:
        yield test_client
    
    # 清理依赖覆盖
    app.dependency_overrides.clear()


@pytest.fixture
def sample_project_data():
    """
    示例项目数据fixture
    
    Returns:
        dict: 示例项目数据
    """
    return {
        "name": "测试小说项目",
        "theme": "修仙世界",
        "genre": "玄幻",
        "description": "一个关于修仙的故事"
    }


@pytest.fixture
def sample_worldview_data():
    """
    示例世界观数据fixture
    
    Returns:
        dict: 示例世界观数据
    """
    return {
        "era_background": "古代修仙时代",
        "geography": "九州大陆",
        "social_structure": "宗门、家族、散修",
        "culture_customs": "崇尚实力",
        "internal_rules": "炼气、筑基、金丹",
        "is_active": True
    }


@pytest.fixture
def sample_character_data():
    """
    示例角色数据fixture
    
    Returns:
        dict: 示例角色数据
    """
    return {
        "name": "林凡",
        "age": 18,
        "appearance": "身材修长，面容清秀",
        "personality": "坚韧不拔",
        "background_story": "出生于偏远山村",
        "abilities": "修炼天赋极高",
        "growth_arc": "从山村少年成长为一代宗师",
        "relationships": {"friends": ["张三"], "enemies": ["王五"]}
    }