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
    
    # ==================== AI生成器功能 ====================
    
    @staticmethod
    def call_ai_api(db: Session, api_config_id: int, model_name: str, prompt: str, stream: bool = False) -> str:
        """
        调用AI API生成内容
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            model_name: 模型名称
            prompt: 提示词
            stream: 是否使用流式输出
            
        Returns:
            str: AI生成的内容
            
        Raises:
            Exception: API调用失败时抛出异常
        """
        # 获取API配置
        config = AIService.get_ai_config_by_id(db, api_config_id)
        if not config:
            raise Exception("AI配置不存在")
        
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
                
                return content
        except Exception as e:
            raise Exception(f"AI API调用失败: {str(e)}")
    
    @staticmethod
    def call_ai_api_stream(db: Session, api_config_id: int, model_name: str, prompt: str):
        """
        调用AI API生成内容（流式输出）
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            model_name: 模型名称
            prompt: 提示词
            
        Yields:
            str: 生成的内容片段
            
        Raises:
            Exception: API调用失败时抛出异常
        """
        # 获取API配置
        config = AIService.get_ai_config_by_id(db, api_config_id)
        if not config:
            raise Exception("AI配置不存在")
        
        # 使用OpenAI库调用API
        try:
            from openai import OpenAI
            
            # 创建OpenAI客户端
            client = OpenAI(
                api_key=config.api_key,
                base_url=config.api_url
            )
            
            # 调用API（流式模式）
            response = client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                stream=True
            )
            
            # 逐块生成内容
            for chunk in response:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content
                    
        except Exception as e:
            raise Exception(f"AI API调用失败: {str(e)}")
    
    @staticmethod
    def generate_inspirations(db: Session, api_config_id: int, input_text: str, count: int, model_name: str) -> List[Dict[str, str]]:
        """
        生成灵感
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            input_text: 用户输入
            count: 生成数量
            model_name: 模型名称
            
        Returns:
            List[Dict[str, str]]: 灵感列表
            
        Raises:
            Exception: 生成失败时抛出异常
        """
        # 构建提示词
        from app.utils.prompt_builder import PromptBuilder
        prompt = PromptBuilder.build_inpiration_prompt(input_text)
        
        # 调用AI API
        content = AIService.call_ai_api(db, api_config_id, model_name, prompt)
        
        # 解析AI返回结果
        inspirations = []
        lines = content.strip().split('\n')
        current_inspiration = None
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            # 尝试匹配格式：1. 情节/角色1：[详细描述]
            if line[0].isdigit() and '：' in line:
                parts = line.split('：', 1)
                if len(parts) == 2:
                    title = parts[0].strip()
                    content_text = parts[1].strip()
                    
                    # 判断类型
                    if '情节' in title:
                        inspiration_type = 'plot'
                    elif '角色' in title:
                        inspiration_type = 'character'
                    else:
                        inspiration_type = 'setting'
                    
                    current_inspiration = {
                        'type': inspiration_type,
                        'content': content_text
                    }
                    inspirations.append(current_inspiration)
        
        # 如果解析失败，返回原始内容
        if not inspirations:
            inspirations.append({
                'type': 'plot',
                'content': content
            })
        
        return inspirations[:count]
    
    @staticmethod
    def generate_worldview(db: Session, api_config_id: int, project_id: int, model_name: str) -> Dict[str, str]:
        """
        生成世界观
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            project_id: 项目ID
            model_name: 模型名称
            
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
        prompt = PromptBuilder.build_worldview_prompt(project_info)
        
        # 调用AI API
        content = AIService.call_ai_api(db, api_config_id, model_name, prompt)
        
        # 解析AI返回结果（这里简化处理，实际可能需要更复杂的解析）
        worldview = {
            'era_background': '',
            'geography': '',
            'social_structure': '',
            'culture_customs': '',
            'internal_rules': ''
        }
        
        # 尝试解析各个字段
        lines = content.split('\n')
        current_field = None
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            if '时代背景' in line or '1.' in line:
                current_field = 'era_background'
            elif '地理环境' in line or '2.' in line:
                current_field = 'geography'
            elif '社会结构' in line or '3.' in line:
                current_field = 'social_structure'
            elif '文化风俗' in line or '4.' in line:
                current_field = 'culture_customs'
            elif '内部逻辑' in line or '5.' in line:
                current_field = 'internal_rules'
            elif current_field and worldview[current_field]:
                worldview[current_field] += '\n' + line
            elif current_field:
                worldview[current_field] = line
        
        # 如果解析失败，将所有内容放入时代背景
        if not worldview['era_background']:
            worldview['era_background'] = content
        
        return worldview
    
    @staticmethod
    def generate_character(db: Session, api_config_id: int, project_id: int, character_type: str, model_name: str) -> Dict[str, Any]:
        """
        生成角色
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            project_id: 项目ID
            character_type: 角色类型
            model_name: 模型名称
            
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
        
        project_info = {
            'name': project.name,
            'theme': project.theme or '',
            'genre': project.genre or ''
        }
        
        # 获取世界观列表
        from app.services.worldview_service import WorldviewService
        worldviews, _ = WorldviewService.get_worldviews_by_project(
            db,
            project_id,
            AIChatMessageQueryParams(page=1, page_size=1, sort_by="created_at", sort_order="desc")
        )
        worldview = worldviews[0] if worldviews else None
        worldview_dict = {
            'era_background': worldview.era_background if worldview else '',
            'social_structure': worldview.social_structure if worldview else '',
            'internal_rules': worldview.internal_rules if worldview else ''
        }
        
        # 构建提示词
        from app.utils.prompt_builder import PromptBuilder
        prompt = PromptBuilder.build_character_prompt(project_info, worldview_dict)
        
        # 调用AI API
        content = AIService.call_ai_api(db, api_config_id, model_name, prompt)
        
        # 解析AI返回结果（简化处理）
        character = {
            'name': '未命名',
            'age': None,
            'appearance': '',
            'personality': '',
            'background_story': '',
            'abilities': '',
            'growth_arc': '',
            'relationships': {}
        }
        
        lines = content.split('\n')
        current_field = None
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
            
            if '姓名' in line or '1.' in line:
                current_field = 'name'
            elif '年龄' in line or '2.' in line:
                current_field = 'age'
            elif '外貌' in line or '3.' in line:
                current_field = 'appearance'
            elif '性格' in line or '4.' in line:
                current_field = 'personality'
            elif '背景' in line or '5.' in line:
                current_field = 'background_story'
            elif '能力' in line or '6.' in line:
                current_field = 'abilities'
            elif '成长' in line or '7.' in line:
                current_field = 'growth_arc'
            elif '关系' in line or '8.' in line:
                current_field = 'relationships'
            elif current_field == 'name' and '：' in line:
                character['name'] = line.split('：', 1)[1].strip()
            elif current_field == 'age' and '：' in line:
                try:
                    character['age'] = int(line.split('：', 1)[1].strip())
                except:
                    pass
            elif current_field and current_field != 'name' and current_field != 'age' and current_field != 'relationships':
                if character[current_field]:
                    character[current_field] += '\n' + line
                else:
                    character[current_field] = line
        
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
        
        # 获取世界观列表
        from app.services.worldview_service import WorldviewService
        from app.schemas.ai_chat_message import AIChatMessageQueryParams
        worldviews, _ = WorldviewService.get_worldviews_by_project(
            db,
            project_id,
            AIChatMessageQueryParams(page=1, page_size=1, sort_by="created_at", sort_order="desc")
        )
        worldview = worldviews[0] if worldviews else None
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
        content = AIService.call_ai_api(db, api_config_id, model_name, prompt)
        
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
        
        project_info = {
            'name': project.name,
            'genre': project.genre or ''
        }
        
        # 获取世界观列表
        from app.services.worldview_service import WorldviewService
        worldviews, _ = WorldviewService.get_worldviews_by_project(
            db,
            project_id,
            AIChatMessageQueryParams(page=1, page_size=1, sort_by="created_at", sort_order="desc")
        )
        worldview = worldviews[0] if worldviews else None
        worldview_dict = {
            'era_background': worldview.era_background if worldview else '',
            'internal_rules': worldview.internal_rules if worldview else ''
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
                project_info, worldview_dict, [], outline_content, i
            )
            
            content = AIService.call_ai_api(db, api_config_id, model_name, prompt)
            
            detailed_outlines.append({
                'chapter_number': i,
                'content': content
            })
        
        return detailed_outlines
    
    @staticmethod
    def generate_chapter(db: Session, api_config_id: int, project_id: int, detailed_outline_id: int, context_chapter_count: int, model_name: str) -> Dict[str, str]:
        """
        生成章节
        
        Args:
            db: 数据库会话
            api_config_id: AI配置ID
            project_id: 项目ID
            detailed_outline_id: 细纲ID
            context_chapter_count: 前几章数量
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
        
        project_info = {
            'name': project.name,
            'genre': project.genre or ''
        }
        
        # 获取世界观列表
        from app.services.worldview_service import WorldviewService
        worldviews, _ = WorldviewService.get_worldviews_by_project(
            db,
            project_id,
            AIChatMessageQueryParams(page=1, page_size=1, sort_by="created_at", sort_order="desc")
        )
        worldview = worldviews[0] if worldviews else None
        worldview_dict = {
            'era_background': worldview.era_background if worldview else '',
            'internal_rules': worldview.internal_rules if worldview else ''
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
        
        # 构建提示词
        from app.utils.prompt_builder import PromptBuilder
        prompt = PromptBuilder.build_chapter_prompt(
            project_info, worldview_dict, [], detailed_outline_content, previous_content
        )
        
        # 调用AI API
        content = AIService.call_ai_api(db, api_config_id, model_name, prompt)
        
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