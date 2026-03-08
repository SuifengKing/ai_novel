"""
数据库模型包
包含所有数据库模型定义
"""

from app.database import Base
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
from app.models.role_template import RoleTemplate

__all__ = [
    "Base",
    "NovelProject",
    "Worldview",
    "Scene",
    "Character",
    "Outline",
    "DetailedOutline",
    "Chapter",
    "AiApiConfig",
    "AiChatTemplate",
    "AiChatSession",
    "AiChatMessage",
    "AICallRecord",
    "Inspiration",
    "RoleTemplate",
]