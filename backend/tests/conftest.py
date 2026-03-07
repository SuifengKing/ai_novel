"""
pytest配置文件
提供测试所需的fixtures和配置
"""

import os
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from pathlib import Path

# 加载测试环境配置文件
from dotenv import load_dotenv

# 获取项目根目录（backend目录）
backend_dir = Path(__file__).parent.parent
env_test_path = backend_dir / ".env.test"

# 加载 .env.test 文件
load_dotenv(env_test_path)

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
from app.models.ai_call_record import AICallRecord
from app.models.inspiration import Inspiration

# 创建测试数据库引擎（使用PostgreSQL）
# 使用测试数据库 ai_novel_test，避免污染生产数据库
TEST_DATABASE_URL = "postgresql://postgres:suifeng@localhost:5432/ai_novel_test"

test_engine = create_engine(
    TEST_DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=3600
)

# 创建测试会话工厂
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)

# 环境变量控制是否清空测试数据（默认清空）
CLEAN_DB_BEFORE_TEST = os.getenv("CLEAN_DB_BEFORE_TEST", "true").lower() == "true"


@pytest.fixture(scope="function")
def db_session():
    """
    数据库会话fixture

    为每个测试函数创建一个独立的数据库会话
    测试结束后自动回滚，确保测试之间互不影响

    优化：
    - 只在第一次创建表结构，后续测试跳过
    - 通过环境变量CLEAN_DB_BEFORE_TEST控制是否清空数据
    """
    # 检查表是否存在
    from sqlalchemy import inspect
    inspector = inspect(test_engine)
    existing_tables = inspector.get_table_names()
    
    # 如果表不存在，则创建所有表
    if not existing_tables or 'novel_projects' not in existing_tables:
        print("首次创建所有表...")
        Base.metadata.create_all(bind=test_engine)
        print(f"创建表后的表: {list(Base.metadata.tables.keys())}")
    else:
        print(f"表已存在，跳过创建: {existing_tables}")

    # 创建会话
    session = TestingSessionLocal()

    # 根据环境变量决定是否清空数据
    if CLEAN_DB_BEFORE_TEST:
        # 清空所有表中的数据（只清空数据，不删除表结构）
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
            session.execute(Base.metadata.tables['ai_call_records'].delete())
            session.commit()
            print("已清空所有表的数据")
        except Exception as e:
            session.rollback()
            print(f"清理数据时出错: {e}")
    else:
        print("跳过清空数据（CLEAN_DB_BEFORE_TEST=false）")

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


@pytest.fixture
def test_api_config():
    """
    测试用API配置fixture
    
    从环境变量读取测试API配置，避免硬编码敏感信息
    
    Returns:
        dict: 测试API配置数据
        
    Note:
        使用前需在.env.test中配置TEST_API_URL、TEST_API_KEY等环境变量
        或直接设置系统环境变量
    """
    return {
        "provider_name": os.getenv("TEST_API_PROVIDER", "iFlow"),
        "api_url": os.getenv("TEST_API_URL", "https://apis.iflow.cn/v1"),
        "api_key": os.getenv("TEST_API_KEY", ""),
        "is_enabled": True
    }


@pytest.fixture
def test_model_name():
    """
    测试用模型名称fixture
    
    Returns:
        str: 测试使用的模型名称
    """
    return os.getenv("TEST_MODEL_NAME", "glm-4.6")


@pytest.fixture
def skip_if_no_api_key(test_api_config):
    """
    如果没有配置API密钥则跳过测试
    
    Args:
        test_api_config: 测试API配置fixture
        
    Note:
        当TEST_API_KEY未配置或为空时跳过需要真实API的测试
    """
    if not test_api_config["api_key"] or test_api_config["api_key"] == "your-test-api-key-here":
        pytest.skip("未配置TEST_API_KEY环境变量，跳过真实API测试")