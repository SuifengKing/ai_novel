"""
AI服务基础类
负责处理AI相关的业务逻辑
"""

from typing import Optional, List, Dict, Any, TYPE_CHECKING
from sqlalchemy.orm import Session
from sqlalchemy import desc, asc

from app.models.ai_api_config import AiApiConfig
from app.models.ai_chat_template import AiChatTemplate
from app.models.ai_chat_session import AiChatSession
from app.models.ai_chat_message import AiChatMessage
from app.models.ai_call_record import AICallRecord
from app.schemas.ai_api_config import AIAPIConfigCreate, AIAPIConfigUpdate, AIAPIConfigQueryParams
from app.schemas.ai_chat_template import AIChatTemplateCreate, AIChatTemplateUpdate, AIChatTemplateQueryParams
from app.schemas.ai_chat_session import AIChatSessionCreate, AIChatSessionUpdate, AIChatSessionQueryParams
from app.schemas.ai_chat_message import AIChatMessageCreate, AIChatMessageQueryParams
from app.schemas.ai_call_record import AICallRecordQueryParams

# 使用TYPE_CHECKING避免循环导入
if TYPE_CHECKING:
    from app.models.novel_project import NovelProject
    from app.models.worldview import Worldview
    from app.models.character import Character
    from app.models.scene import Scene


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
    
    # ==================== AI生成器功能 ====================
    
    @staticmethod
    def call_ai_api(db: Session, api_config_id: int, model_name: str, prompt: str, stream: bool = False, call_type: str = "chat", project_id: Optional[int] = None) -> str:
        """
        调用AI API生成内容（带调用记录）
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            model_name: 模型名称
            prompt: 提示词
            stream: 是否使用流式输出
            call_type: 调用类型
            project_id: 项目ID
            
        Returns:
            str: AI生成的内容
            
        Raises:
            Exception: API调用失败时抛出异常
        """
        import time
        from datetime import datetime
        
        # 记录开始时间
        start_time = time.time()
        
        # 获取API配置
        config = AIService.get_ai_config_by_id(db, api_config_id)
        if not config:
            raise Exception("AI配置不存在")
        
        # 初始化记录变量
        ai_response_raw = None
        status = "success"
        error_message = None
        prompt_tokens = None
        completion_tokens = None
        total_tokens = None
        
        # 使用OpenAI库调用API
        try:
            from openai import OpenAI
            
            # 创建OpenAI客户端
            client = OpenAI(
                api_key=config.api_key,
                base_url=config.api_url
            )
            
            # 调用API
            if stream:
                # 流式输出模式
                response = client.chat.completions.create(
                    model=model_name,
                    messages=[
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7,
                    stream=True
                )
                
                # 收集流式输出
                content = ""
                for chunk in response:
                    if chunk.choices[0].delta.content:
                        content += chunk.choices[0].delta.content
                
                ai_response_raw = content
                return content
            else:
                # 非流式模式
                response = client.chat.completions.create(
                    model=model_name,
                    messages=[
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.7
                )
                
                # 检查响应
                if not hasattr(response, 'choices') or response.choices is None or len(response.choices) == 0:
                    raise Exception("AI API返回了无效的响应")
                
                # 获取生成的内容
                content = response.choices[0].message.content
                if content is None:
                    content = ""
                
                ai_response_raw = content
                
                # 获取token使用情况
                if hasattr(response, 'usage') and response.usage:
                    prompt_tokens = response.usage.prompt_tokens
                    completion_tokens = response.usage.completion_tokens
                    total_tokens = response.usage.total_tokens
                
                return content
        except Exception as e:
            status = "failed"
            error_message = str(e)
            raise Exception(f"AI API调用失败: {str(e)}")
        finally:
            # 计算耗时
            duration_ms = int((time.time() - start_time) * 1000)
            
            # 记录AI调用
            try:
                AIService.create_ai_call_record(
                    db=db,
                    api_config_id=api_config_id,
                    project_id=project_id,
                    call_type=call_type,
                    model_name=model_name,
                    ai_response_raw=ai_response_raw,
                    prompt_used=prompt,
                    status=status,
                    error_message=error_message,
                    prompt_tokens=prompt_tokens,
                    completion_tokens=completion_tokens,
                    total_tokens=total_tokens,
                    duration_ms=duration_ms
                )
            except Exception as record_error:
                # 记录失败不影响主流程
                print(f"记录AI调用失败: {str(record_error)}")
    
    @staticmethod
    def get_response_format(model):
        """
        根据 Pydantic 模型生成 OpenAI 的 response_format 配置

        Args:
            model: Pydantic v2 模型类（如 WorldviewStructuredOutput）

        Returns:
            dict: 可直接用于 OpenAI API 的 response_format 参数

        Example:
            response_format = AIService.get_response_format(WorldviewStructuredOutput)
            client.chat.completions.create(..., response_format=response_format)
        """
        from pydantic import BaseModel

        if not issubclass(model, BaseModel):
            raise TypeError("model 必须是 pydantic.BaseModel 的子类")

        schema_name = model.__name__

        return {
            "type": "json_schema",
            "json_schema": {
                "name": schema_name,
                "schema": model.model_json_schema(),
                "strict": True,
            }
        }

    @staticmethod
    def call_ai_api_structured(db: Session, api_config_id: int, model_name: str, prompt: str, response_format, call_type: str = "chat", project_id: Optional[int] = None):
        """
        调用AI API生成结构化输出内容（带调用记录）
        使用 create + 手动解析的方式，即使解析失败也能保存原始响应

        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            model_name: 模型名称
            prompt: 提示词
            response_format: 响应格式（Pydantic模型）
            call_type: 调用类型
            project_id: 项目ID

        Returns:
            解析后的结构化数据

        Raises:
            Exception: API调用失败时抛出异常
        """
        import time
        import json
        from pydantic import ValidationError

        # 记录开始时间
        start_time = time.time()

        # 获取API配置
        config = AIService.get_ai_config_by_id(db, api_config_id)
        if not config:
            raise Exception("AI配置不存在")

        # 初始化记录变量
        ai_response_raw = None
        status = "success"
        error_message = None
        prompt_tokens = None
        completion_tokens = None
        total_tokens = None

        # 使用OpenAI库调用API
        try:
            from openai import OpenAI

            # 创建OpenAI客户端
            client = OpenAI(
                api_key=config.api_key,
                base_url=config.api_url
            )

            # 生成 response_format 配置
            response_format_config = AIService.get_response_format(response_format)

            # 调用API（使用 create + 手动解析）
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=1.0,
                response_format=response_format_config
            )

            # 获取模型返回的原始内容
            content_origin = response.choices[0].message.content
            ai_response_raw = content_origin

            # 获取token使用情况
            if hasattr(response, 'usage') and response.usage:
                prompt_tokens = response.usage.prompt_tokens
                completion_tokens = response.usage.completion_tokens
                total_tokens = response.usage.total_tokens

            # 手动解析JSON内容
            try:
                parsed_data = json.loads(content_origin)
                parsed_content = response_format.model_validate(parsed_data)
                return parsed_content
            except (json.JSONDecodeError, ValidationError) as e:
                # 解析失败，但原始内容已保存
                status = "parse_failed"  # API调用成功，但解析失败
                error_message = f"解析失败: {str(e)}"
                # 抛出异常，让调用方知道解析失败了
                raise Exception(f"AI返回内容解析失败: {str(e)}")

        except Exception as e:
            # 区分是API调用失败还是解析失败
            if ai_response_raw is None:
                # API调用失败
                status = "failed"
                error_message = str(e)
                raise Exception(f"AI API调用失败: {str(e)}")
            else:
                # 解析失败，已经在上面处理了
                raise
        finally:
            # 计算耗时
            duration_ms = int((time.time() - start_time) * 1000)

            # 记录AI调用
            try:
                AIService.create_ai_call_record(
                    db=db,
                    api_config_id=api_config_id,
                    project_id=project_id,
                    call_type=call_type,
                    model_name=model_name,
                    ai_response_raw=ai_response_raw,
                    prompt_used=prompt,
                    status=status,
                    error_message=error_message,
                    prompt_tokens=prompt_tokens,
                    completion_tokens=completion_tokens,
                    total_tokens=total_tokens,
                    duration_ms=duration_ms
                )
            except Exception as record_error:
                # 记录失败不影响主流程
                print(f"记录AI调用失败: {str(record_error)}")
    
    @staticmethod
    def generate_inspirations(
        db: Session, 
        api_config_id: int, 
        custom_prompt: str, 
        count: int, 
        model_name: str
    ) -> str:
        """
        生成灵感
        
        使用系统预设的"网文主编"角色模板生成灵感内容

        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            custom_prompt: 用户输入的想法或关键词（自定义提示词）
            count: 生成数量
            model_name: 模型名称

        Returns:
            str: AI生成的完整灵感内容

        Raises:
            Exception: 生成失败或角色模板不存在时抛出异常
        """
        # 获取默认角色模板（网文主编）
        from app.services.role_template_service import RoleTemplateService
        role_template = RoleTemplateService.get_default_role_template_by_generator(db, "inspiration")
        
        # 检查角色模板是否存在
        if not role_template:
            raise Exception("未找到灵感生成的默认角色模板，请先初始化系统模板")
        
        # 构建用户消息列表
        from app.utils.prompt_builder import PromptBuilder
        user_messages = PromptBuilder.build_inspiration_user_messages(custom_prompt, count)
        
        # 使用带系统提示词的调用方式（支持多条用户消息）
        content = AIService._call_ai_with_system_prompt(
            db=db,
            api_config_id=api_config_id,
            model_name=model_name,
            system_prompt=role_template.system_prompt,
            user_messages=user_messages,
            call_type="inspiration"
        )

        return content
    
    @staticmethod
    def _call_ai_with_system_prompt(
        db: Session,
        api_config_id: int,
        model_name: str,
        system_prompt: str,
        user_messages: List[str],
        call_type: str = "chat",
        project_id: Optional[int] = None
    ) -> str:
        """
        使用系统提示词调用AI API（内部方法）
        
        支持多条用户消息，每条消息独立发送
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            model_name: 模型名称
            system_prompt: 系统提示词（角色定义、任务、约束、输出格式）
            user_messages: 用户消息列表（动态数据，如用户输入、项目信息等）
            call_type: 调用类型
            project_id: 项目ID
            
        Returns:
            str: AI生成的内容
            
        Raises:
            Exception: API调用失败时抛出异常
        """
        import time
        from datetime import datetime
        
        # 记录开始时间
        start_time = time.time()
        
        # 获取API配置
        config = AIService.get_ai_config_by_id(db, api_config_id)
        if not config:
            raise Exception("AI配置不存在")
        
        # 初始化记录变量
        ai_response_raw = None
        status = "success"
        error_message = None
        prompt_tokens = None
        completion_tokens = None
        total_tokens = None
        
        # 构建消息列表：系统消息 + 多条用户消息
        messages = [{"role": "system", "content": system_prompt}]
        for msg in user_messages:
            messages.append({"role": "user", "content": msg})
        
        # 组合完整提示词用于记录
        user_messages_str = "\n\n".join([f"[User Message {i+1}]\n{msg}" for i, msg in enumerate(user_messages)])
        full_prompt = f"[System]\n{system_prompt}\n\n{user_messages_str}"
        
        # 使用OpenAI库调用API
        try:
            from openai import OpenAI
            
            # 创建OpenAI客户端
            client = OpenAI(
                api_key=config.api_key,
                base_url=config.api_url
            )
            
            # 调用API（使用系统提示词 + 多条用户消息）
            response = client.chat.completions.create(
                model=model_name,
                messages=messages,
                temperature=0.7
            )
            
            # 检查响应
            if not hasattr(response, 'choices') or response.choices is None or len(response.choices) == 0:
                raise Exception("AI API返回了无效的响应")
            
            # 获取生成的内容
            content = response.choices[0].message.content
            if content is None:
                content = ""
            
            ai_response_raw = content
            
            # 获取token使用情况
            if hasattr(response, 'usage') and response.usage:
                prompt_tokens = response.usage.prompt_tokens
                completion_tokens = response.usage.completion_tokens
                total_tokens = response.usage.total_tokens
            
            return content
        except Exception as e:
            status = "failed"
            error_message = str(e)
            raise Exception(f"AI API调用失败: {str(e)}")
        finally:
            # 计算耗时
            duration_ms = int((time.time() - start_time) * 1000)
            
            # 记录AI调用
            try:
                AIService.create_ai_call_record(
                    db=db,
                    api_config_id=api_config_id,
                    project_id=project_id,
                    call_type=call_type,
                    model_name=model_name,
                    ai_response_raw=ai_response_raw,
                    prompt_used=full_prompt,
                    status=status,
                    error_message=error_message,
                    prompt_tokens=prompt_tokens,
                    completion_tokens=completion_tokens,
                    total_tokens=total_tokens,
                    duration_ms=duration_ms
                )
            except Exception as record_error:
                # 记录失败不影响主流程
                print(f"记录AI调用失败: {str(record_error)}")
    
    @staticmethod
    def _call_ai_structured_with_system_prompt(
        db: Session,
        api_config_id: int,
        model_name: str,
        system_prompt: str,
        user_messages: List[str],
        response_format,
        call_type: str = "chat",
        project_id: Optional[int] = None
    ):
        """
        使用系统提示词调用AI API生成结构化输出（内部方法）
        
        支持多条用户消息，每条消息独立发送
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            model_name: 模型名称
            system_prompt: 系统提示词（角色定义、任务、约束、输出格式）
            user_messages: 用户消息列表（动态数据，如项目信息、世界观数据等）
            response_format: 响应格式（Pydantic模型）
            call_type: 调用类型
            project_id: 项目ID
            
        Returns:
            解析后的结构化数据
            
        Raises:
            Exception: API调用失败时抛出异常
        """
        import time
        import json
        from pydantic import ValidationError
        
        # 记录开始时间
        start_time = time.time()
        
        # 获取API配置
        config = AIService.get_ai_config_by_id(db, api_config_id)
        if not config:
            raise Exception("AI配置不存在")
        
        # 初始化记录变量
        ai_response_raw = None
        status = "success"
        error_message = None
        prompt_tokens = None
        completion_tokens = None
        total_tokens = None
        
        # 构建消息列表：系统消息 + 多条用户消息
        messages = [{"role": "system", "content": system_prompt}]
        for msg in user_messages:
            messages.append({"role": "user", "content": msg})
        
        # 组合完整提示词用于记录
        user_messages_str = "\n\n".join([f"[User Message {i+1}]\n{msg}" for i, msg in enumerate(user_messages)])
        full_prompt = f"[System]\n{system_prompt}\n\n{user_messages_str}"
        
        # 使用OpenAI库调用API
        try:
            from openai import OpenAI
            
            # 创建OpenAI客户端
            client = OpenAI(
                api_key=config.api_key,
                base_url=config.api_url
            )
            
            # 生成 response_format 配置
            response_format_config = AIService.get_response_format(response_format)
            
            # 调用API（使用系统提示词 + 多条用户消息 + 结构化输出）
            response = client.chat.completions.create(
                model=model_name,
                messages=messages,
                temperature=1.0,
                response_format=response_format_config
            )
            
            # 获取模型返回的原始内容
            content_origin = response.choices[0].message.content
            ai_response_raw = content_origin
            
            # 获取token使用情况
            if hasattr(response, 'usage') and response.usage:
                prompt_tokens = response.usage.prompt_tokens
                completion_tokens = response.usage.completion_tokens
                total_tokens = response.usage.total_tokens
            
            # 手动解析JSON内容
            try:
                parsed_data = json.loads(content_origin)
                parsed_content = response_format.model_validate(parsed_data)
                return parsed_content
            except (json.JSONDecodeError, ValidationError) as e:
                # 解析失败，但原始内容已保存
                status = "parse_failed"
                error_message = f"解析失败: {str(e)}"
                raise Exception(f"AI返回内容解析失败: {str(e)}")
                
        except Exception as e:
            # 区分是API调用失败还是解析失败
            if ai_response_raw is None:
                # API调用失败
                status = "failed"
                error_message = str(e)
                raise Exception(f"AI API调用失败: {str(e)}")
            else:
                # 解析失败，已经在上面处理了
                raise
        finally:
            # 计算耗时
            duration_ms = int((time.time() - start_time) * 1000)
            
            # 记录AI调用
            try:
                AIService.create_ai_call_record(
                    db=db,
                    api_config_id=api_config_id,
                    project_id=project_id,
                    call_type=call_type,
                    model_name=model_name,
                    ai_response_raw=ai_response_raw,
                    prompt_used=full_prompt,
                    status=status,
                    error_message=error_message,
                    prompt_tokens=prompt_tokens,
                    completion_tokens=completion_tokens,
                    total_tokens=total_tokens,
                    duration_ms=duration_ms
                )
            except Exception as record_error:
                # 记录失败不影响主流程
                print(f"记录AI调用失败: {str(record_error)}")
    
    @staticmethod
    def generate_worldview(db: Session, api_config_id: int, project_id: int, model_name: str, custom_prompt: Optional[str] = None) -> Dict[str, str]:
        """
        生成世界观（使用结构化输出）
        
        使用系统预设的"世界观架构师"角色模板生成世界观内容

        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            project_id: 项目ID
            model_name: 模型名称
            custom_prompt: 自定义提示词
            
        Returns:
            Dict[str, str]: 世界观信息
            
        Raises:
            Exception: 生成失败或角色模板不存在时抛出异常
        """
        # 获取项目信息
        from app.services.project_service import ProjectService
        project = ProjectService.get_project_by_id(db, project_id)
        if not project:
            raise Exception("项目不存在")
        
        # 获取默认角色模板（世界观架构师）
        from app.services.role_template_service import RoleTemplateService
        role_template = RoleTemplateService.get_default_role_template_by_generator(db, "worldview")
        
        # 检查角色模板是否存在
        if not role_template:
            raise Exception("未找到世界观生成的默认角色模板，请先初始化系统模板")
        
        # 构建用户消息列表
        from app.utils.prompt_builder import PromptBuilder
        user_messages = PromptBuilder.build_worldview_user_messages(project, custom_prompt)
        
        # 导入结构化输出模型
        from app.schemas.ai_structured_output import WorldviewStructuredOutput
        
        # 使用带系统提示词的结构化输出调用（支持多条用户消息）
        parsed_content = AIService._call_ai_structured_with_system_prompt(
            db=db,
            api_config_id=api_config_id,
            model_name=model_name,
            system_prompt=role_template.system_prompt,
            user_messages=user_messages,
            response_format=WorldviewStructuredOutput,
            call_type="worldview",
            project_id=project_id
        )
        
        # 将结构化输出转换为字典
        worldview = {
            'era_background': parsed_content.era_background,
            'geography': parsed_content.geography,
            'social_structure': parsed_content.social_structure,
            'culture_customs': parsed_content.culture_customs,
            'internal_rules': parsed_content.internal_rules,
            'others': parsed_content.others
        }
        
        return worldview
    
    @staticmethod
    def generate_character(db: Session, api_config_id: int, project_id: int, model_name: str, custom_prompt: Optional[str] = None) -> Dict[str, Any]:
        """
        生成角色（使用结构化输出）
        
        使用系统预设的"角色设计师"角色模板生成角色信息

        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            project_id: 项目ID
            model_name: 模型名称
            custom_prompt: 自定义提示词

        Returns:
            Dict[str, Any]: 角色信息

        Raises:
            Exception: 生成失败或角色模板不存在时抛出异常
        """
        # 获取项目信息
        from app.services.project_service import ProjectService
        project = ProjectService.get_project_by_id(db, project_id)
        if not project:
            raise Exception("项目不存在")

        # 获取激活的世界观
        from app.services.worldview_service import WorldviewService
        worldview = WorldviewService.get_active_worldview_by_project(db, project_id)

        # 获取已有角色列表
        from app.services.character_service import CharacterService
        from app.schemas.character import CharacterQueryParams
        existing_characters, _ = CharacterService.get_characters_by_project(
            db,
            project_id,
            CharacterQueryParams(page=1, page_size=100, sort_by="created_at", sort_order="desc")
        )

        # 获取默认角色模板（角色设计师）
        from app.services.role_template_service import RoleTemplateService
        role_template = RoleTemplateService.get_default_role_template_by_generator(db, "character")
        
        # 检查角色模板是否存在
        if not role_template:
            raise Exception("未找到角色生成的默认角色模板，请先初始化系统模板")
        
        # 构建用户消息列表
        from app.utils.prompt_builder import PromptBuilder
        user_messages = PromptBuilder.build_character_user_messages(project, worldview, existing_characters, custom_prompt)

        # 导入结构化输出模型
        from app.schemas.ai_structured_output import CharacterStructuredOutput

        # 使用带系统提示词的结构化输出调用（支持多条用户消息）
        parsed_content = AIService._call_ai_structured_with_system_prompt(
            db=db,
            api_config_id=api_config_id,
            model_name=model_name,
            system_prompt=role_template.system_prompt,
            user_messages=user_messages,
            response_format=CharacterStructuredOutput,
            call_type="character",
            project_id=project_id
        )

        # 将结构化输出转换为字典
        character = {
            'name': parsed_content.name,
            'age': parsed_content.age,
            'appearance': parsed_content.appearance,
            'personality': parsed_content.personality,
            'background_story': parsed_content.background_story,
            'abilities': parsed_content.abilities,
            'growth_arc': parsed_content.growth_arc,
            'relationships': parsed_content.relationships,
            'others': parsed_content.others
        }
        
        return character
    
    @staticmethod
    def generate_outline(db: Session, api_config_id: int, project_id: int, model_name: str, custom_prompt: Optional[str] = None) -> Dict[str, Any]:
        """
        生成大纲
        
        使用系统预设的"剧情策划师"角色模板生成大纲内容

        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            project_id: 项目ID
            model_name: 模型名称
            custom_prompt: 自定义提示词（可选）

        Returns:
            Dict[str, Any]: 大纲信息

        Raises:
            Exception: 生成失败或角色模板不存在时抛出异常
        """
        # 获取项目信息
        from app.services.project_service import ProjectService
        project = ProjectService.get_project_by_id(db, project_id)
        if not project:
            raise Exception("项目不存在")

        # 获取激活的世界观
        from app.services.worldview_service import WorldviewService
        worldview = WorldviewService.get_active_worldview_by_project(db, project_id)
        if not worldview:
            raise Exception("项目没有激活的世界观")

        # 获取项目的所有角色
        from app.services.character_service import CharacterService
        from app.schemas.character import CharacterQueryParams
        characters, _ = CharacterService.get_characters_by_project(
            db,
            project_id,
            CharacterQueryParams(page=1, page_size=100, sort_by="created_at", sort_order="desc")
        )

        # 获取项目的所有场景
        from app.services.scene_service import SceneService
        from app.schemas.scene import SceneQueryParams
        scenes, _ = SceneService.get_scenes_by_project(
            db,
            project_id,
            SceneQueryParams(page=1, page_size=100, sort_by="created_at", sort_order="desc")
        )

        # 获取默认角色模板（剧情策划师）
        from app.services.role_template_service import RoleTemplateService
        role_template = RoleTemplateService.get_default_role_template_by_generator(db, "outline")
        
        # 检查角色模板是否存在
        if not role_template:
            raise Exception("未找到大纲生成的默认角色模板，请先初始化系统模板")

        # 构建用户消息列表
        from app.utils.prompt_builder import PromptBuilder
        user_messages = PromptBuilder.build_outline_user_messages(project, worldview, characters, scenes, custom_prompt)

        # 使用带系统提示词的调用方式（支持多条用户消息）
        content = AIService._call_ai_with_system_prompt(
            db=db,
            api_config_id=api_config_id,
            model_name=model_name,
            system_prompt=role_template.system_prompt,
            user_messages=user_messages,
            call_type="outline",
            project_id=project_id
        )

        # 直接返回内容
        return {
            'content': content
        }
    
    @staticmethod
    def generate_detailed_outline(
        db: Session,
        api_config_id: int,
        project_id: int,
        model_name: str,
        custom_prompt: Optional[str] = None
    ) -> str:
        """
        生成细纲
        
        使用系统预设的"细纲师"角色模板生成细纲内容

        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            project_id: 项目ID
            model_name: 模型名称
            custom_prompt: 自定义提示词（可选，用户可以在其中描述生成要求，如"生成第1-10章的细纲"）

        Returns:
            str: 细纲内容（纯文本Markdown格式）

        Raises:
            Exception: 生成失败或角色模板不存在时抛出异常
        """
        # 获取项目信息
        from app.services.project_service import ProjectService
        project = ProjectService.get_project_by_id(db, project_id)
        if not project:
            raise Exception("项目不存在")

        # 获取激活的世界观
        from app.services.worldview_service import WorldviewService
        worldview = WorldviewService.get_active_worldview_by_project(db, project_id)

        # 获取激活的大纲
        from app.services.outline_service import OutlineService
        outline = OutlineService.get_active_outline_by_project(db, project_id)
        if not outline:
            raise Exception("项目没有激活的大纲")

        outline_content = outline.content or ''

        # 获取项目的所有角色
        from app.services.character_service import CharacterService
        from app.schemas.character import CharacterQueryParams
        characters, _ = CharacterService.get_characters_by_project(
            db,
            project_id,
            CharacterQueryParams(page=1, page_size=100, sort_by="created_at", sort_order="desc")
        )

        # 获取项目的所有场景
        from app.services.scene_service import SceneService
        from app.schemas.scene import SceneQueryParams
        scenes, _ = SceneService.get_scenes_by_project(
            db,
            project_id,
            SceneQueryParams(page=1, page_size=100, sort_by="created_at", sort_order="desc")
        )

        # 获取默认角色模板（细纲师）
        from app.services.role_template_service import RoleTemplateService
        role_template = RoleTemplateService.get_default_role_template_by_generator(db, "detailed_outline")
        
        # 检查角色模板是否存在
        if not role_template:
            raise Exception("未找到细纲生成的默认角色模板，请先初始化系统模板")

        # 构建用户消息列表
        from app.utils.prompt_builder import PromptBuilder
        user_messages = PromptBuilder.build_detailed_outline_user_messages(
            project, worldview, characters, scenes, outline_content, custom_prompt
        )

        # 使用带系统提示词的调用方式（支持多条用户消息）
        content = AIService._call_ai_with_system_prompt(
            db=db,
            api_config_id=api_config_id,
            model_name=model_name,
            system_prompt=role_template.system_prompt,
            user_messages=user_messages,
            call_type="detailed_outline",
            project_id=project_id
        )

        # 直接返回生成的内容
        return content
    
    @staticmethod
    def generate_chapter(db: Session, api_config_id: int, project_id: int, chapter_number: int, context_chapter_count: int, future_outline_count: int, model_name: str, custom_prompt: Optional[str] = None) -> Dict[str, str]:
        """
        生成章节
        
        使用系统预设的"网文作家"角色模板生成章节内容

        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            project_id: 项目ID
            chapter_number: 章节序号
            context_chapter_count: 前几章数量
            future_outline_count: 后续细纲数量
            model_name: 模型名称
            custom_prompt: 自定义提示词（可选）

        Returns:
            Dict[str, str]: 章节信息

        Raises:
            Exception: 生成失败或角色模板不存在时抛出异常
        """
        # 获取项目信息
        from app.services.project_service import ProjectService
        project = ProjectService.get_project_by_id(db, project_id)
        if not project:
            raise Exception("项目不存在")

        # 获取激活的世界观
        from app.services.worldview_service import WorldviewService
        worldview = WorldviewService.get_active_worldview_by_project(db, project_id)

        # 根据章节序号获取细纲信息
        from app.services.detailed_outline_service import DetailedOutlineService
        detailed_outline = DetailedOutlineService.get_detailed_outline_by_chapter_number(db, project_id, chapter_number)
        if not detailed_outline:
            raise Exception(f"章节序号 {chapter_number} 对应的细纲不存在")

        detailed_outline_content = detailed_outline.content or ''

        # 获取项目激活的大纲
        from app.services.outline_service import OutlineService
        outline = OutlineService.get_active_outline_by_project(db, project_id)
        outline_content = outline.content if outline else ''

        # 获取项目的所有角色
        from app.services.character_service import CharacterService
        from app.schemas.ai_chat_message import AIChatMessageQueryParams
        characters, _ = CharacterService.get_characters_by_project(
            db,
            project_id,
            AIChatMessageQueryParams(page=1, page_size=100, sort_by="created_at", sort_order="asc")
        )

        # 获取项目的所有场景
        from app.services.scene_service import SceneService
        from app.schemas.scene import SceneQueryParams
        scenes, _ = SceneService.get_scenes_by_project(
            db,
            project_id,
            SceneQueryParams(page=1, page_size=100, sort_by="created_at", sort_order="asc")
        )

        # 获取前几章内容作为上下文（排除当前要生成的章节）
        from app.services.chapter_service import ChapterService
        previous_chapters = ChapterService.get_previous_chapters_by_number_range(
            db, project_id, chapter_number, context_chapter_count
        )
        previous_content = ''

        for chapter in previous_chapters:
            if chapter.content:
                previous_content += f"\n\n第{chapter.chapter_number}章：{chapter.title}\n{chapter.content}"

        # 获取后续几章的细纲作为提示
        future_outline_content = ''
        if future_outline_count > 0:
            # 查询后续的细纲
            from app.services.detailed_outline_service import DetailedOutlineService
            from app.schemas.detailed_outline import DetailedOutlineQueryParams
            future_outlines, _ = DetailedOutlineService.get_detailed_outlines_by_project(
                db,
                project_id,
                DetailedOutlineQueryParams(page=1, page_size=future_outline_count, sort_by="chapter_number", sort_order="asc")
            )
            # 过滤出当前章节之后的细纲
            for fo in future_outlines:
                if fo.chapter_number and fo.chapter_number > chapter_number:
                    future_outline_content += f"\n\n第{fo.chapter_number}章细纲：\n{fo.content}"

        # 获取默认角色模板（网文作家）
        from app.services.role_template_service import RoleTemplateService
        role_template = RoleTemplateService.get_default_role_template_by_generator(db, "chapter")
        
        # 检查角色模板是否存在
        if not role_template:
            raise Exception("未找到章节生成的默认角色模板，请先初始化系统模板")

        # 构建用户消息列表
        from app.utils.prompt_builder import PromptBuilder
        user_messages = PromptBuilder.build_chapter_user_messages(
            project, worldview, characters, scenes, outline_content, detailed_outline_content, previous_content, future_outline_content, custom_prompt
        )

        # 使用带系统提示词的调用方式（支持多条用户消息）
        content = AIService._call_ai_with_system_prompt(
            db=db,
            api_config_id=api_config_id,
            model_name=model_name,
            system_prompt=role_template.system_prompt,
            user_messages=user_messages,
            call_type="chapter",
            project_id=project_id
        )

        # 直接返回纯文本内容
        return content
    
    @staticmethod
    def generate_scene(
        db: Session,
        api_config_id: int,
        project_id: int,
        model_name: str,
        custom_prompt: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        生成场景（使用结构化输出）
        
        使用系统预设的"场景架构师"角色模板生成场景信息
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            project_id: 项目ID
            model_name: 模型名称
            custom_prompt: 自定义提示词（用于指定具体要生成的场景描述或额外要求）
            
        Returns:
            List[Dict[str, Any]]: 场景列表
            
        Raises:
            Exception: 生成失败或角色模板不存在时抛出异常
        """
        # 获取项目信息
        from app.services.project_service import ProjectService
        project = ProjectService.get_project_by_id(db, project_id)
        if not project:
            raise Exception("项目不存在")
        
        # 获取激活的世界观
        from app.services.worldview_service import WorldviewService
        worldview = WorldviewService.get_active_worldview_by_project(db, project_id)
        
        # 获取已有场景列表（保留完整对象）
        from app.services.scene_service import SceneService
        from app.schemas.scene import SceneQueryParams
        existing_scenes, _ = SceneService.get_scenes_by_project(
            db,
            project_id,
            SceneQueryParams(page=1, page_size=20, sort_by="created_at", sort_order="desc")
        )
        
        # 获取默认角色模板（场景架构师）
        from app.services.role_template_service import RoleTemplateService
        role_template = RoleTemplateService.get_default_role_template_by_generator(db, "scene")
        
        # 检查角色模板是否存在
        if not role_template:
            raise Exception("未找到场景生成的默认角色模板，请先初始化系统模板")
        
        # 构建用户消息列表
        from app.utils.prompt_builder import PromptBuilder
        user_messages = PromptBuilder.build_scene_user_messages(
            project, worldview, existing_scenes, custom_prompt
        )
        
        # 导入结构化输出模型
        from app.schemas.ai_structured_output import SceneStructuredOutput
        
        # 使用带系统提示词的结构化输出调用（支持多条用户消息）
        parsed_content = AIService._call_ai_structured_with_system_prompt(
            db=db,
            api_config_id=api_config_id,
            model_name=model_name,
            system_prompt=role_template.system_prompt,
            user_messages=user_messages,
            response_format=SceneStructuredOutput,
            call_type="scene",
            project_id=project_id
        )
        
        # 将结构化输出转换为字典
        scene = {
            'name': parsed_content.name,
            'scene_type': parsed_content.scene_type,
            'description': parsed_content.description,
            'others': parsed_content.others
        }
        
        return scene
    
    # ==================== AI调用记录管理 ====================
    
    @staticmethod
    def create_ai_call_record(
        db: Session,
        api_config_id: int,
        call_type: str,
        model_name: str,
        ai_response_raw: Optional[str],
        prompt_used: str,
        status: str,
        error_message: Optional[str] = None,
        prompt_tokens: Optional[int] = None,
        completion_tokens: Optional[int] = None,
        total_tokens: Optional[int] = None,
        duration_ms: Optional[int] = None,
        project_id: Optional[int] = None
    ) -> AICallRecord:
        """
        创建AI调用记录
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            call_type: 调用类型
            model_name: 模型名称
            ai_response_raw: AI原始响应
            prompt_used: 使用的提示词
            status: 调用状态
            error_message: 错误信息
            prompt_tokens: 提示词使用的token数量
            completion_tokens: 完成内容使用的token数量
            total_tokens: 总共使用的token数量
            duration_ms: 调用耗时
            project_id: 项目ID
            
        Returns:
            AICallRecord: 创建的记录对象
        """
        try:
            record = AICallRecord(
                api_config_id=api_config_id,
                project_id=project_id,
                call_type=call_type,
                model_name=model_name,
                ai_response_raw=ai_response_raw,
                prompt_used=prompt_used,
                status=status,
                error_message=error_message,
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=total_tokens,
                duration_ms=duration_ms
            )
            
            db.add(record)
            db.commit()
            db.refresh(record)
            
            return record
        except Exception as e:
            db.rollback()
            raise Exception(f"创建AI调用记录失败: {str(e)}")
    
    @staticmethod
    def get_ai_call_record_by_id(db: Session, record_id: int) -> Optional[AICallRecord]:
        """根据ID获取AI调用记录"""
        return db.query(AICallRecord).filter(AICallRecord.id == record_id).first()
    
    @staticmethod
    def get_ai_call_records(db: Session, query_params: AICallRecordQueryParams) -> tuple[List[AICallRecord], int]:
        """获取AI调用记录列表"""
        query = db.query(AICallRecord)
        
        if query_params.call_type:
            query = query.filter(AICallRecord.call_type == query_params.call_type)
        
        if query_params.status:
            query = query.filter(AICallRecord.status == query_params.status)
        
        if query_params.project_id:
            query = query.filter(AICallRecord.project_id == query_params.project_id)
        
        if query_params.api_config_id:
            query = query.filter(AICallRecord.api_config_id == query_params.api_config_id)
        
        if query_params.sort_order == "desc":
            query = query.order_by(desc(getattr(AICallRecord, query_params.sort_by)))
        else:
            query = query.order_by(asc(getattr(AICallRecord, query_params.sort_by)))
        
        total = query.count()
        offset = (query_params.page - 1) * query_params.page_size
        records = query.offset(offset).limit(query_params.page_size).all()
        
        return records, total