"""
AI调用记录模型
用于记录所有AI调用的详细信息，包括AI响应、提示词、状态等
支持追溯和分析AI调用历史
"""

from sqlalchemy import Column, Integer, String, Text, DateTime, Index
from sqlalchemy.sql import func
from app.database import Base


class AICallRecord(Base):
    """
    AI调用记录模型
    
    用于记录所有AI调用的详细信息，包括AI响应、提示词、状态等
    支持追溯和分析AI调用历史
    """
    
    __tablename__ = "ai_call_records"
    
    # 主键
    id = Column(Integer, primary_key=True, index=True, comment="记录ID")
    
    # 关联信息
    api_config_id = Column(Integer, nullable=False, comment="使用的AI API配置ID")
    project_id = Column(Integer, nullable=True, comment="关联的项目ID（可选）")
    
    # 调用信息
    call_type = Column(String(50), nullable=False, comment="调用类型（chat-普通对话、inspiration-灵感生成、worldview-世界观生成、character-角色生成、scene-场景生成、outline-大纲生成、detailed_outline-细纲生成、chapter-章节生成）")
    model_name = Column(String(100), nullable=False, comment="使用的模型名称")
    
    # 输入输出
    ai_response_raw = Column(Text, nullable=True, comment="AI返回的原始响应内容")
    prompt_used = Column(Text, nullable=True, comment="实际使用的完整提示词")
    
    # 状态信息
    status = Column(String(20), nullable=False, comment="调用状态（success-成功、parse_failed-解析失败、failed-失败、timeout-超时）")
    error_message = Column(Text, nullable=True, comment="错误信息（如果失败）")
    
    # 统计信息
    prompt_tokens = Column(Integer, nullable=True, comment="提示词使用的token数量")
    completion_tokens = Column(Integer, nullable=True, comment="完成内容使用的token数量")
    total_tokens = Column(Integer, nullable=True, comment="总共使用的token数量")
    duration_ms = Column(Integer, nullable=True, comment="调用耗时（毫秒）")
    
    # 时间戳
    created_at = Column(DateTime(timezone=True), server_default=func.now(), comment="创建时间")
    
    # 索引
    __table_args__ = (
        Index('idx_ai_call_records_api_config_id', 'api_config_id'),
        Index('idx_ai_call_records_project_id', 'project_id'),
        Index('idx_ai_call_records_call_type', 'call_type'),
        Index('idx_ai_call_records_created_at', 'created_at'),
        Index('idx_ai_call_records_status', 'status'),
        {'comment': 'AI调用记录表'}
    )