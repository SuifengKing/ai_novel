"""
AI服务基础类
负责处理AI相关的业务逻辑
"""

from typing import Optional, List, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import desc, asc

from app.models.ai_api_config import AiApiConfig
from app.models.ai_chat_template import AiChatTemplate
from app.models.ai_chat_session import AiChatSession
from app.models.ai_chat_message import AiChatMessage
from app.schemas.ai_api_config import AIAPIConfigCreate, AIAPIConfigUpdate, AIAPIConfigQueryParams
from app.schemas.ai_chat_template import AIChatTemplateCreate, AIChatTemplateUpdate, AIChatTemplateQueryParams
from app.schemas.ai_chat_session import AIChatSessionCreate, AIChatSessionUpdate, AIChatSessionQueryParams
from app.schemas.ai_chat_message import AIChatMessageCreate, AIChatMessageQueryParams


class AIService:
    """
    AI服务基础类
    
    提供AI配置、对话模板、对话会话和对话消息的增删改查等业务逻辑
    """
    
    # ==================== AI API配置管理 ====================
    
    @staticmethod
    def create_ai_config(db: Session, config_data: AIAPIConfigCreate) -> AiApiConfig:
        """
        创建AI API配置
        
        Args:
            db: 数据库会话
            config_data: 创建配置的请求数据
            
        Returns:
            AiApiConfig: 创建的配置对象
            
        Raises:
            Exception: 创建失败时抛出异常
        """
        try:
            config = AiApiConfig(
                provider_name=config_data.provider_name,
                api_url=config_data.api_url,
                api_key=config_data.api_key,
                is_enabled=config_data.is_enabled
            )
            
            db.add(config)
            db.commit()
            db.refresh(config)
            
            return config
        except Exception as e:
            db.rollback()
            raise Exception(f"创建AI配置失败: {str(e)}")
    
    @staticmethod
    def get_ai_config_by_id(db: Session, config_id: int) -> Optional[AiApiConfig]:
        """根据ID获取AI配置"""
        return db.query(AiApiConfig).filter(
            AiApiConfig.id == config_id,
            AiApiConfig.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def update_ai_config(db: Session, config_id: int, config_data: AIAPIConfigUpdate) -> Optional[AiApiConfig]:
        """更新AI配置"""
        try:
            config = AIService.get_ai_config_by_id(db, config_id)
            if not config:
                return None
            
            update_data = config_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(config, field, value)
            
            db.commit()
            db.refresh(config)
            
            return config
        except Exception as e:
            db.rollback()
            raise Exception(f"更新AI配置失败: {str(e)}")
    
    @staticmethod
    def delete_ai_config(db: Session, config_id: int) -> bool:
        """删除AI配置（软删除）"""
        try:
            config = AIService.get_ai_config_by_id(db, config_id)
            if not config:
                return False
            
            from datetime import datetime
            config.deleted_at = datetime.utcnow()
            db.commit()
            
            return True
        except Exception as e:
            db.rollback()
            raise Exception(f"删除AI配置失败: {str(e)}")
    
    @staticmethod
    def get_ai_configs(db: Session, query_params: AIAPIConfigQueryParams) -> tuple[List[AiApiConfig], int]:
        """获取AI配置列表"""
        query = db.query(AiApiConfig).filter(AiApiConfig.deleted_at.is_(None))
        
        if query_params.provider_name:
            query = query.filter(AiApiConfig.provider_name == query_params.provider_name)
        
        if query_params.is_enabled is not None:
            query = query.filter(AiApiConfig.is_enabled == query_params.is_enabled)
        
        if query_params.sort_order == "desc":
            query = query.order_by(desc(getattr(AiApiConfig, query_params.sort_by)))
        else:
            query = query.order_by(asc(getattr(AiApiConfig, query_params.sort_by)))
        
        total = query.count()
        offset = (query_params.page - 1) * query_params.page_size
        configs = query.offset(offset).limit(query_params.page_size).all()
        
        return configs, total
    
    @staticmethod
    def get_models_from_api(db: Session, config_id: int) -> List[Dict[str, Any]]:
        """
        从AI服务商API获取模型列表
        
        Args:
            db: 数据库会话
            config_id: 配置ID
            
        Returns:
            List[Dict[str, Any]]: 模型列表
            
        Note:
            使用真实的OpenAI API调用获取模型列表
            模型名称通过参数传递，不写死在代码中
        """
        config = AIService.get_ai_config_by_id(db, config_id)
        if not config:
            raise Exception("AI配置不存在")
        
        # 使用OpenAI库调用真实的API获取模型列表
        try:
            from openai import OpenAI
            
            # 创建OpenAI客户端，使用配置中的API URL和API Key
            client = OpenAI(
                api_key=config.api_key,
                base_url=config.api_url
            )
            
            # 调用API获取模型列表
            models_response = client.models.list()
            
            # 将模型列表转换为标准格式
            models = []
            for model in models_response.data:
                models.append({
                    "id": model.id,
                    "name": model.id,  # 使用模型ID作为名称
                    "description": f"模型: {model.id}"
                })
            
            return models
        except Exception as e:
            raise Exception(f"获取模型列表失败: {str(e)}")
    
    # ==================== AI对话模板管理 ====================
    
    @staticmethod
    def create_chat_template(db: Session, template_data: AIChatTemplateCreate) -> AiChatTemplate:
        """创建AI对话模板"""
        try:
            template = AiChatTemplate(
                name=template_data.name,
                role_setting=template_data.role_setting,
                system_prompt=template_data.system_prompt
            )
            
            db.add(template)
            db.commit()
            db.refresh(template)
            
            return template
        except Exception as e:
            db.rollback()
            raise Exception(f"创建对话模板失败: {str(e)}")
    
    @staticmethod
    def get_chat_template_by_id(db: Session, template_id: int) -> Optional[AiChatTemplate]:
        """根据ID获取对话模板"""
        return db.query(AiChatTemplate).filter(
            AiChatTemplate.id == template_id,
            AiChatTemplate.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def update_chat_template(db: Session, template_id: int, template_data: AIChatTemplateUpdate) -> Optional[AiChatTemplate]:
        """更新对话模板"""
        try:
            template = AIService.get_chat_template_by_id(db, template_id)
            if not template:
                return None
            
            update_data = template_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(template, field, value)
            
            db.commit()
            db.refresh(template)
            
            return template
        except Exception as e:
            db.rollback()
            raise Exception(f"更新对话模板失败: {str(e)}")
    
    @staticmethod
    def delete_chat_template(db: Session, template_id: int) -> bool:
        """删除对话模板（软删除）"""
        try:
            template = AIService.get_chat_template_by_id(db, template_id)
            if not template:
                return False
            
            from datetime import datetime
            template.deleted_at = datetime.utcnow()
            db.commit()
            
            return True
        except Exception as e:
            db.rollback()
            raise Exception(f"删除对话模板失败: {str(e)}")
    
    @staticmethod
    def get_chat_templates(db: Session, query_params: AIChatTemplateQueryParams) -> tuple[List[AiChatTemplate], int]:
        """获取对话模板列表"""
        query = db.query(AiChatTemplate).filter(AiChatTemplate.deleted_at.is_(None))
        
        if query_params.name:
            query = query.filter(AiChatTemplate.name.like(f"%{query_params.name}%"))
        
        if query_params.sort_order == "desc":
            query = query.order_by(desc(getattr(AiChatTemplate, query_params.sort_by)))
        else:
            query = query.order_by(asc(getattr(AiChatTemplate, query_params.sort_by)))
        
        total = query.count()
        offset = (query_params.page - 1) * query_params.page_size
        templates = query.offset(offset).limit(query_params.page_size).all()
        
        return templates, total
    
    # ==================== AI对话会话管理 ====================
    
    @staticmethod
    def create_chat_session(db: Session, session_data: AIChatSessionCreate) -> AiChatSession:
        """创建AI对话会话"""
        try:
            session = AiChatSession(
                template_id=session_data.template_id,
                api_config_id=session_data.api_config_id,
                session_name=session_data.session_name
            )
            
            db.add(session)
            db.commit()
            db.refresh(session)
            
            return session
        except Exception as e:
            db.rollback()
            raise Exception(f"创建对话会话失败: {str(e)}")
    
    @staticmethod
    def get_chat_session_by_id(db: Session, session_id: int) -> Optional[AiChatSession]:
        """根据ID获取对话会话"""
        return db.query(AiChatSession).filter(
            AiChatSession.id == session_id,
            AiChatSession.deleted_at.is_(None)
        ).first()
    
    @staticmethod
    def update_chat_session(db: Session, session_id: int, session_data: AIChatSessionUpdate) -> Optional[AiChatSession]:
        """更新对话会话"""
        try:
            session = AIService.get_chat_session_by_id(db, session_id)
            if not session:
                return None
            
            update_data = session_data.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(session, field, value)
            
            db.commit()
            db.refresh(session)
            
            return session
        except Exception as e:
            db.rollback()
            raise Exception(f"更新对话会话失败: {str(e)}")
    
    @staticmethod
    def delete_chat_session(db: Session, session_id: int) -> bool:
        """删除对话会话（软删除）"""
        try:
            session = AIService.get_chat_session_by_id(db, session_id)
            if not session:
                return False
            
            from datetime import datetime
            session.deleted_at = datetime.utcnow()
            db.commit()
            
            return True
        except Exception as e:
            db.rollback()
            raise Exception(f"删除对话会话失败: {str(e)}")
    
    @staticmethod
    def get_chat_sessions(db: Session, query_params: AIChatSessionQueryParams) -> tuple[List[AiChatSession], int]:
        """获取对话会话列表"""
        query = db.query(AiChatSession).filter(AiChatSession.deleted_at.is_(None))
        
        if query_params.template_id:
            query = query.filter(AiChatSession.template_id == query_params.template_id)
        
        if query_params.api_config_id:
            query = query.filter(AiChatSession.api_config_id == query_params.api_config_id)
        
        if query_params.sort_order == "desc":
            query = query.order_by(desc(getattr(AiChatSession, query_params.sort_by)))
        else:
            query = query.order_by(asc(getattr(AiChatSession, query_params.sort_by)))
        
        total = query.count()
        offset = (query_params.page - 1) * query_params.page_size
        sessions = query.offset(offset).limit(query_params.page_size).all()
        
        return sessions, total
    
    # ==================== AI对话消息管理 ====================
    
    @staticmethod
    def create_chat_message(db: Session, session_id: int, message_data: AIChatMessageCreate) -> AiChatMessage:
        """创建AI对话消息"""
        try:
            message = AiChatMessage(
                session_id=session_id,
                role=message_data.role,
                content=message_data.content
            )
            
            db.add(message)
            db.commit()
            db.refresh(message)
            
            return message
        except Exception as e:
            db.rollback()
            raise Exception(f"创建对话消息失败: {str(e)}")
    
    @staticmethod
    def get_chat_messages_by_session(
        db: Session,
        session_id: int,
        query_params: AIChatMessageQueryParams
    ) -> tuple[List[AiChatMessage], int]:
        """获取对话会话的消息列表"""
        query = db.query(AiChatMessage).filter(AiChatMessage.session_id == session_id)
        
        if query_params.role:
            query = query.filter(AiChatMessage.role == query_params.role)
        
        if query_params.sort_order == "desc":
            query = query.order_by(desc(getattr(AiChatMessage, query_params.sort_by)))
        else:
            query = query.order_by(asc(getattr(AiChatMessage, query_params.sort_by)))
        
        total = query.count()
        offset = (query_params.page - 1) * query_params.page_size
        messages = query.offset(offset).limit(query_params.page_size).all()
        
        return messages, total