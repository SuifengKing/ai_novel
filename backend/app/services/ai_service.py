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
from app.models.ai_call_record import AICallRecord
from app.schemas.ai_api_config import AIAPIConfigCreate, AIAPIConfigUpdate, AIAPIConfigQueryParams
from app.schemas.ai_chat_template import AIChatTemplateCreate, AIChatTemplateUpdate, AIChatTemplateQueryParams
from app.schemas.ai_chat_session import AIChatSessionCreate, AIChatSessionUpdate, AIChatSessionQueryParams
from app.schemas.ai_chat_message import AIChatMessageCreate, AIChatMessageQueryParams
from app.schemas.ai_call_record import AICallRecordQueryParams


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
    def generate_inspirations(db: Session, api_config_id: int, input_text: str, count: int, model_name: str) -> str:
        """
        生成灵感
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            input_text: 用户输入
            count: 生成数量
            model_name: 模型名称
            
        Returns:
            str: AI生成的完整灵感内容
            
        Raises:
            Exception: 生成失败时抛出异常
        """
        # 构建提示词
        from app.utils.prompt_builder import PromptBuilder
        prompt = PromptBuilder.build_inpiration_prompt(input_text, count)
        
        # 调用AI API
        content = AIService.call_ai_api(db, api_config_id, model_name, prompt, call_type="inspiration")
        
        # 直接返回完整内容
        return content
    
    @staticmethod
    def generate_worldview(db: Session, api_config_id: int, project_id: int, model_name: str, custom_prompt: Optional[str] = None) -> Dict[str, str]:
        """
        生成世界观（使用结构化输出）
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            project_id: 项目ID
            model_name: 模型名称
            custom_prompt: 自定义提示词
            
        Returns:
            Dict[str, str]: 世界观信息
            
        Raises:
            Exception: 生成失败时抛出异常
        """
        # 获取项目信息
        from app.services.project_service import ProjectService
        project = ProjectService.get_project_by_id(db, project_id)
        if not project:
            raise Exception("项目不存在")
        
        project_info = {
            'name': project.name,
            'theme': project.theme or '',
            'genre': project.genre or '',
            'description': project.description or ''
        }
        
        # 构建提示词
        from app.utils.prompt_builder import PromptBuilder
        prompt = PromptBuilder.build_worldview_prompt(project_info, custom_prompt)
        
        # 导入结构化输出模型
        from app.schemas.ai_structured_output import WorldviewStructuredOutput
        
        # 调用AI API（使用结构化输出）
        parsed_content = AIService.call_ai_api_structured(
            db=db,
            api_config_id=api_config_id,
            model_name=model_name,
            prompt=prompt,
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
    def generate_character(db: Session, api_config_id: int, project_id: int, character_type: str, model_name: str, custom_prompt: Optional[str] = None) -> Dict[str, Any]:
        """
        生成角色（使用结构化输出）
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            project_id: 项目ID
            character_type: 角色类型
            model_name: 模型名称
            custom_prompt: 自定义提示词
            
        Returns:
            Dict[str, Any]: 角色信息
            
        Raises:
            Exception: 生成失败时抛出异常
        """
        # 获取项目信息
        from app.services.project_service import ProjectService
        project = ProjectService.get_project_by_id(db, project_id)
        if not project:
            raise Exception("项目不存在")
        
        # 获取激活的世界观
        from app.services.worldview_service import WorldviewService
        worldviews, _ = WorldviewService.get_worldviews_by_project(
            db,
            project_id,
            AIChatMessageQueryParams(page=1, page_size=100, sort_by="created_at", sort_order="desc")
        )
        # 查找激活的世界观
        worldview = None
        for wv in worldviews:
            if wv.is_active:
                worldview = wv
                break
        # 如果没有激活的世界观，使用最新的一个
        if not worldview and worldviews:
            worldview = worldviews[0]
        
        worldview_dict = {
            'era_background': worldview.era_background if worldview else '',
            'geography': worldview.geography if worldview else '',
            'social_structure': worldview.social_structure if worldview else '',
            'culture_customs': worldview.culture_customs if worldview else '',
            'internal_rules': worldview.internal_rules if worldview else '',
            'others': worldview.others if worldview else ''
        }
        
        # 构建提示词（传入角色类型和自定义提示词）
        from app.utils.prompt_builder import PromptBuilder
        prompt = PromptBuilder.build_character_prompt(project, worldview_dict, character_type, custom_prompt)
        
        # 导入结构化输出模型
        from app.schemas.ai_structured_output import CharacterStructuredOutput
        
        # 调用AI API（使用结构化输出）
        parsed_content = AIService.call_ai_api_structured(
            db=db,
            api_config_id=api_config_id,
            model_name=model_name,
            prompt=prompt,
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
    def generate_outline(db: Session, api_config_id: int, project_id: int, character_ids: List[int], model_name: str) -> Dict[str, Any]:
        """
        生成大纲
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            project_id: 项目ID
            character_ids: 角色ID列表
            model_name: 模型名称
            
        Returns:
            Dict[str, Any]: 大纲信息
            
        Raises:
            Exception: 生成失败时抛出异常
        """
        # 获取项目信息
        from app.services.project_service import ProjectService
        project = ProjectService.get_project_by_id(db, project_id)
        if not project:
            raise Exception("项目不存在")
        
        project_info = {
            'name': project.name,
            'theme': project.theme or '',
            'genre': project.genre or '',
            'description': project.description or ''
        }
        
        # 获取激活的世界观
        from app.services.worldview_service import WorldviewService
        worldviews, _ = WorldviewService.get_worldviews_by_project(
            db,
            project_id,
            AIChatMessageQueryParams(page=1, page_size=100, sort_by="created_at", sort_order="desc")
        )
        # 查找激活的世界观
        worldview = None
        for wv in worldviews:
            if wv.is_active:
                worldview = wv
                break
        # 如果没有激活的世界观，使用最新的一个
        if not worldview and worldviews:
            worldview = worldviews[0]
        worldview_dict = {
            'era_background': worldview.era_background if worldview else '',
            'social_structure': worldview.social_structure if worldview else '',
            'internal_rules': worldview.internal_rules if worldview else ''
        }
        
        # 获取角色信息
        from app.services.character_service import CharacterService
        characters = []
        for char_id in character_ids:
            char = CharacterService.get_character_by_id(db, char_id)
            if char:
                characters.append({
                    'name': char.name,
                    'background_story': char.background_story or ''
                })
        
        # 构建提示词
        from app.utils.prompt_builder import PromptBuilder
        prompt = PromptBuilder.build_outline_prompt(project_info, worldview_dict, characters)
        
        # 调用AI API
        content = AIService.call_ai_api(db, api_config_id, model_name, prompt, call_type="outline", project_id=project_id)
        
        # 解析AI返回结果（简化处理）
        outline = {
            'content': content,
            'structure': {
                'chapters': []
            }
        }
        
        # 尝试解析章节
        lines = content.split('\n')
        current_chapter = None
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # 尝试匹配章节格式：第一章：标题
            if '第' in line and '章' in line and '：' in line:
                if current_chapter:
                    outline['structure']['chapters'].append(current_chapter)
                
                parts = line.split('：', 1)
                title = parts[1].strip() if len(parts) > 1 else line
                current_chapter = {
                    'number': len(outline['structure']['chapters']) + 1,
                    'title': title,
                    'summary': ''
                }
            elif current_chapter:
                current_chapter['summary'] += '\n' + line
        
        if current_chapter:
            outline['structure']['chapters'].append(current_chapter)
        
        return outline
    
    @staticmethod
    def generate_detailed_outline(db: Session, api_config_id: int, project_id: int, outline_id: int, chapter_count: int, model_name: str) -> List[Dict[str, Any]]:
        """
        生成细纲
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            project_id: 项目ID
            outline_id: 大纲ID
            chapter_count: 章节数量
            model_name: 模型名称
            
        Returns:
            List[Dict[str, Any]]: 细纲列表
            
        Raises:
            Exception: 生成失败时抛出异常
        """
        # 获取项目信息
        from app.services.project_service import ProjectService
        project = ProjectService.get_project_by_id(db, project_id)
        if not project:
            raise Exception("项目不存在")
        
        # 获取激活的世界观
        from app.services.worldview_service import WorldviewService
        worldviews, _ = WorldviewService.get_worldviews_by_project(
            db,
            project_id,
            AIChatMessageQueryParams(page=1, page_size=100, sort_by="created_at", sort_order="desc")
        )
        # 查找激活的世界观
        worldview = None
        for wv in worldviews:
            if wv.is_active:
                worldview = wv
                break
        # 如果没有激活的世界观，使用最新的一个
        if not worldview and worldviews:
            worldview = worldviews[0]
        worldview_dict = {
            'era_background': worldview.era_background if worldview else '',
            'geography': worldview.geography if worldview else '',
            'social_structure': worldview.social_structure if worldview else '',
            'culture_customs': worldview.culture_customs if worldview else '',
            'internal_rules': worldview.internal_rules if worldview else '',
            'others': worldview.others if worldview else ''
        }
        
        # 获取大纲信息
        from app.services.outline_service import OutlineService
        outline = OutlineService.get_outline_by_id(db, outline_id)
        if not outline:
            raise Exception("大纲不存在")
        
        outline_content = outline.content or ''
        
        # 构建提示词并生成细纲
        from app.utils.prompt_builder import PromptBuilder
        detailed_outlines = []
        
        for i in range(1, chapter_count + 1):
            prompt = PromptBuilder.build_detailed_outline_prompt(
                project, worldview_dict, [], outline_content, i
            )
            
            content = AIService.call_ai_api(db, api_config_id, model_name, prompt, call_type="detailed_outline", project_id=project_id)
            
            detailed_outlines.append({
                'chapter_number': i,
                'content': content
            })
        
        return detailed_outlines
    
    @staticmethod
    def generate_chapter(db: Session, api_config_id: int, project_id: int, detailed_outline_id: int, context_chapter_count: int, future_outline_count: int, model_name: str) -> Dict[str, str]:
        """
        生成章节
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            project_id: 项目ID
            detailed_outline_id: 细纲ID
            context_chapter_count: 前几章数量
            future_outline_count: 后续细纲数量
            model_name: 模型名称
            
        Returns:
            Dict[str, str]: 章节信息
            
        Raises:
            Exception: 生成失败时抛出异常
        """
        # 获取项目信息
        from app.services.project_service import ProjectService
        project = ProjectService.get_project_by_id(db, project_id)
        if not project:
            raise Exception("项目不存在")
        
        # 获取激活的世界观
        from app.services.worldview_service import WorldviewService
        worldviews, _ = WorldviewService.get_worldviews_by_project(
            db,
            project_id,
            AIChatMessageQueryParams(page=1, page_size=100, sort_by="created_at", sort_order="desc")
        )
        # 查找激活的世界观
        worldview = None
        for wv in worldviews:
            if wv.is_active:
                worldview = wv
                break
        # 如果没有激活的世界观，使用最新的一个
        if not worldview and worldviews:
            worldview = worldviews[0]
        worldview_dict = {
            'era_background': worldview.era_background if worldview else '',
            'geography': worldview.geography if worldview else '',
            'social_structure': worldview.social_structure if worldview else '',
            'culture_customs': worldview.culture_customs if worldview else '',
            'internal_rules': worldview.internal_rules if worldview else '',
            'others': worldview.others if worldview else ''
        }
        
        # 获取细纲信息
        from app.services.detailed_outline_service import DetailedOutlineService
        detailed_outline = DetailedOutlineService.get_detailed_outline_by_id(db, detailed_outline_id)
        if not detailed_outline:
            raise Exception("细纲不存在")
        
        detailed_outline_content = detailed_outline.content or ''
        
        # 获取前几章内容作为上下文
        from app.services.chapter_service import ChapterService
        from app.schemas.chapter import ChapterQueryParams
        previous_chapters = []
        if context_chapter_count > 0:
            previous_chapters, _ = ChapterService.get_chapters_by_project(
                db,
                project_id,
                ChapterQueryParams(page=1, page_size=context_chapter_count, sort_by="chapter_number", sort_order="desc")
            )
        previous_content = ''
        
        for i, chapter in enumerate(previous_chapters[-context_chapter_count:] if context_chapter_count > 0 else []):
            if chapter.content:
                previous_content += f"\n\n第{chapter.chapter_number}章：{chapter.title}\n{chapter.content}"
        
        # 获取后续几章的细纲作为提示
        future_outline_content = ''
        if future_outline_count > 0:
            # 获取当前细纲的章节序号
            current_chapter_number = detailed_outline.chapter_number if detailed_outline.chapter_number else 0
            # 查询后续的细纲
            from app.services.detailed_outline_service import DetailedOutlineService
            future_outlines, _ = DetailedOutlineService.get_detailed_outlines_by_project(
                db,
                project_id,
                AIChatMessageQueryParams(page=1, page_size=future_outline_count, sort_by="chapter_number", sort_order="asc")
            )
            # 过滤出当前章节之后的细纲
            for fo in future_outlines:
                if fo.chapter_number and fo.chapter_number > current_chapter_number:
                    future_outline_content += f"\n\n第{fo.chapter_number}章细纲：\n{fo.content}"
        
        # 构建提示词
        from app.utils.prompt_builder import PromptBuilder
        prompt = PromptBuilder.build_chapter_prompt(
            project_info, worldview_dict, [], detailed_outline_content, previous_content, future_outline_content
        )
        
        # 调用AI API
        content = AIService.call_ai_api(db, api_config_id, model_name, prompt, call_type="chapter", project_id=project_id)
        
        # 解析章节标题和内容
        lines = content.split('\n')
        title = f"第{detailed_outline.chapter_number}章"
        chapter_content = content
        
        # 尝试提取标题
        for line in lines[:5]:
            if '第' in line and '章' in line and '：' in line:
                title = line.strip()
                break
        
        return {
            'chapter_number': detailed_outline.chapter_number,
            'title': title,
            'content': chapter_content
        }
    
    @staticmethod
    def generate_scene(
        db: Session,
        api_config_id: int,
        project_id: int,
        scene_type: Optional[str],
        input_text: Optional[str],
        count: int,
        model_name: str,
        custom_prompt: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        生成场景（使用结构化输出）
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            project_id: 项目ID
            scene_type: 场景类型
            input_text: 用户输入
            count: 生成数量
            model_name: 模型名称
            custom_prompt: 自定义提示词
            
        Returns:
            List[Dict[str, Any]]: 场景列表
            
        Raises:
            Exception: 生成失败时抛出异常
        """
        # 获取项目信息
        from app.services.project_service import ProjectService
        project = ProjectService.get_project_by_id(db, project_id)
        if not project:
            raise Exception("项目不存在")
        
        project_info = {
            'name': project.name,
            'theme': project.theme or '',
            'genre': project.genre or '',
            'description': project.description or ''
        }
        
        # 获取激活的世界观
        from app.services.worldview_service import WorldviewService
        worldviews, _ = WorldviewService.get_worldviews_by_project(
            db,
            project_id,
            AIChatMessageQueryParams(page=1, page_size=100, sort_by="created_at", sort_order="desc")
        )
        # 查找激活的世界观
        worldview = None
        for wv in worldviews:
            if wv.is_active:
                worldview = wv
                break
        # 如果没有激活的世界观，使用最新的一个
        if not worldview and worldviews:
            worldview = worldviews[0]
        
        worldview_dict = {
            'era_background': worldview.era_background if worldview else '',
            'geography': worldview.geography if worldview else '',
            'social_structure': worldview.social_structure if worldview else '',
            'internal_rules': worldview.internal_rules if worldview else ''
        }
        
        # 获取已有场景列表
        from app.services.scene_service import SceneService
        existing_scenes, _ = SceneService.get_scenes_by_project(
            db,
            project_id,
            AIChatMessageQueryParams(page=1, page_size=20, sort_by="created_at", sort_order="desc")
        )
        existing_scenes_list = [{'name': s.name, 'description': s.description} for s in existing_scenes]
        
        # 构建提示词
        from app.utils.prompt_builder import PromptBuilder
        prompt = PromptBuilder.build_scene_prompt(
            project_info, worldview_dict, existing_scenes_list, input_text, custom_prompt
        )
        
        # 导入结构化输出模型
        from app.schemas.ai_structured_output import SceneStructuredOutput
        
        # 调用AI API（使用结构化输出）
        parsed_content = AIService.call_ai_api_structured(
            db=db,
            api_config_id=api_config_id,
            model_name=model_name,
            prompt=prompt,
            response_format=SceneStructuredOutput,
            call_type="scene",
            project_id=project_id
        )
        
        # 将结构化输出转换为字典
        scene = {
            'name': parsed_content.name,
            'scene_type': parsed_content.scene_type,
            'description': parsed_content.description,
            'geography': parsed_content.geography,
            'atmosphere': parsed_content.atmosphere,
            'environment_features': parsed_content.environment_features,
            'visual_architecture': parsed_content.visual_architecture,
            'sensory_details': parsed_content.sensory_details,
            'controlling_force': parsed_content.controlling_force,
            'survival_rules': parsed_content.survival_rules,
            'resources_output': parsed_content.resources_output,
            'core_function': parsed_content.core_function,
            'potential_crisis': parsed_content.potential_crisis,
            'hidden_secret': parsed_content.hidden_secret,
            'entry_conditions': parsed_content.entry_conditions,
            'time_flow': parsed_content.time_flow,
            'scene_evolution': parsed_content.scene_evolution,
            'others': parsed_content.others
        }
        
        # 注意：场景生成器目前只生成单个场景，如需生成多个场景，需要修改提示词和返回格式
        return [scene]
    
    @staticmethod
    def _parse_scene_response(content: str) -> List[Dict[str, Any]]:
        """
        解析场景生成器的响应
        
        Args:
            content: AI返回的原始内容
            
        Returns:
            List[Dict[str, Any]]: 解析后的场景列表
        """
        scenes = []
        lines = content.split('\n')
        current_scene = None
        current_section = None
        current_subsection = None
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # 检测场景标题
            if line.startswith('##') and '场景' in line:
                if current_scene:
                    scenes.append(current_scene)
                # 提取场景名称
                scene_name = line.replace('##', '').replace('[', '').replace(']', '').strip()
                if ':' in scene_name:
                    scene_name = scene_name.split(':')[-1].strip()
                current_scene = {
                    'name': scene_name or '未命名场景',
                    'scene_type': '',
                    'description': '',
                    'geography': '',
                    'atmosphere': '',
                    'environment_features': '',
                    'visual_architecture': '',
                    'sensory_details': '',
                    'controlling_force': '',
                    'survival_rules': '',
                    'resources_output': '',
                    'core_function': '',
                    'potential_crisis': '',
                    'hidden_secret': '',
                    'entry_conditions': '',
                    'time_flow': '',
                    'scene_evolution': '',
                    'others': ''
                }
                current_section = None
                current_subsection = None
            
            elif current_scene:
                # 检测章节
                if line.startswith('###'):
                    current_section = line.replace('###', '').replace('[', '').replace(']', '').strip()
                    current_subsection = None
                elif line.startswith('####'):
                    current_subsection = line.replace('####', '').replace('[', '').replace(']', '').strip()
                elif line.startswith('-') or line.startswith('**'):
                    # 提取内容
                    content_line = line.lstrip('-').lstrip('*').strip()
                    if content_line.endswith(':'):
                        continue  # 跳过标题行
                    if content_line:
                        # 根据当前章节和子章节，将内容添加到对应字段
                        if current_subsection:
                            if '地理坐标' in current_subsection or '整体氛围' in current_subsection or '环境特征' in current_subsection:
                                key = 'environment_features'
                            elif '建筑风格' in current_subsection or '标志性景观' in current_subsection or '感官细节' in current_subsection:
                                key = 'sensory_details'
                            elif '控制势力' in current_subsection or '生存法则' in current_subsection or '资源与产出' in current_subsection:
                                key = 'survival_rules'
                            elif '核心功能' in current_subsection or '潜在危机' in current_subsection or '隐藏秘密' in current_subsection:
                                key = 'potential_crisis'
                            elif '进出条件' in current_subsection or '时间流速' in current_subsection or '场景演化' in current_subsection:
                                key = 'scene_evolution'
                            else:
                                key = 'description'
                        elif current_section:
                            if '场景类型' in current_section:
                                key = 'scene_type'
                            elif '场景详细信息' in current_section:
                                key = 'description'
                            elif '其他补充信息' in current_section:
                                key = 'others'
                            else:
                                key = 'description'
                        else:
                            key = 'description'
                        
                        if current_scene[key]:
                            current_scene[key] += '\n' + content_line
                        else:
                            current_scene[key] = content_line
        
        # 添加最后一个场景
        if current_scene:
            scenes.append(current_scene)
        
        # 如果解析失败，返回原始内容
        if not scenes:
            scenes.append({
                'name': '生成的场景',
                'scene_type': '',
                'description': content,
                'geography': '',
                'atmosphere': '',
                'environment_features': '',
                'visual_architecture': '',
                'sensory_details': '',
                'controlling_force': '',
                'survival_rules': '',
                'resources_output': '',
                'core_function': '',
                'potential_crisis': '',
                'hidden_secret': '',
                'entry_conditions': '',
                'time_flow': '',
                'scene_evolution': '',
                'others': ''
            })
        
        return scenes
    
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