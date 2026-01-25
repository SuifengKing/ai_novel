"""
AI功能API路由
提供AI配置、对话和生成器功能接口
"""

from fastapi import APIRouter, Depends, HTTPException, Query, Response, Body
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
import json
from openai import OpenAI

from app.database import get_db
from app.services.ai_service import AIService
from app.schemas.ai_api_config import (
    AIAPIConfigCreate,
    AIAPIConfigUpdate,
    AIAPIConfigResponse,
    AIAPIConfigListResponse,
    AIAPIConfigQueryParams,
    ModelListResponse
)
from app.schemas.ai_chat_template import (
    AIChatTemplateCreate,
    AIChatTemplateUpdate,
    AIChatTemplateResponse,
    AIChatTemplateListResponse,
    AIChatTemplateQueryParams
)
from app.schemas.ai_chat_session import (
    AIChatSessionCreate,
    AIChatSessionUpdate,
    AIChatSessionResponse,
    AIChatSessionListResponse,
    AIChatSessionQueryParams
)
from app.schemas.ai_chat_message import (
    AIChatMessageCreate,
    AIChatMessageResponse,
    AIChatMessageListResponse,
    AIChatMessageQueryParams
)
from app.schemas.ai_generator import (
    InspirationGeneratorRequest,
    InspirationGeneratorResponse,
    WorldviewGeneratorRequest,
    WorldviewGeneratorResponse,
    CharacterGeneratorRequest,
    CharacterGeneratorResponse,
    OutlineGeneratorRequest,
    OutlineGeneratorResponse,
    DetailedOutlineGeneratorRequest,
    DetailedOutlineGeneratorResponse,
    ChapterGeneratorRequest,
    ChapterGeneratorResponse,
    SceneGeneratorRequest,
    SceneGeneratorResponse
)
from app.schemas.ai_call_record import (
    AICallRecordResponse,
    AICallRecordListResponse,
    AICallRecordQueryParams
)
from app.utils.response import success_response

# 创建路由器
router = APIRouter()


# ==================== AI API配置管理 ====================

@router.post(
    "/ai/api-configs",
    summary="创建AI API配置",
    description="创建新的AI API配置，包含服务商名称、API URL和API Key"
)
def create_ai_config(
    config_data: AIAPIConfigCreate,
    db: Session = Depends(get_db)
):
    """创建AI API配置"""
    try:
        config = AIService.create_ai_config(db, config_data)
        config_response = AIAPIConfigResponse.model_validate(config)
        return Response(
            content=success_response(data=config_response, message="创建成功", code=201).model_dump_json(),
            status_code=201,
            media_type="application/json"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/ai/api-configs",
    summary="获取AI配置列表",
    description="获取AI API配置列表，支持分页、排序和过滤"
)
def get_ai_configs(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量"),
    sort_by: str = Query("created_at", description="排序字段"),
    sort_order: str = Query("desc", pattern="^(asc|desc)$", description="排序方向"),
    provider_name: str = Query(None, description="服务商名称过滤"),
    is_enabled: bool = Query(None, description="是否启用过滤"),
    db: Session = Depends(get_db)
):
    """获取AI配置列表"""
    query_params = AIAPIConfigQueryParams(
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order,
        provider_name=provider_name,
        is_enabled=is_enabled
    )

    configs, total = AIService.get_ai_configs(db, query_params)
    total_pages = (total + page_size - 1) // page_size

    # 将SQLAlchemy模型列表转换为Pydantic模型列表
    config_items = [AIAPIConfigResponse.model_validate(c) for c in configs]

    list_response = AIAPIConfigListResponse(
        items=config_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

    return success_response(data=list_response, message="获取成功", code=200)


@router.put(
    "/ai/api-configs/{config_id}",
    summary="更新AI配置",
    description="根据配置ID更新AI配置信息"
)
def update_ai_config(
    config_id: int,
    config_data: AIAPIConfigUpdate,
    db: Session = Depends(get_db)
):
    """更新AI配置"""
    config = AIService.update_ai_config(db, config_id, config_data)
    if not config:
        raise HTTPException(status_code=404, detail="配置不存在")

    config_response = AIAPIConfigResponse.model_validate(config)
    return success_response(data=config_response, message="更新成功", code=200)


@router.delete(
    "/ai/api-configs/{config_id}",
    summary="删除AI配置",
    description="根据配置ID删除AI配置（软删除）"
)
def delete_ai_config(
    config_id: int,
    db: Session = Depends(get_db)
):
    """删除AI配置"""
    success = AIService.delete_ai_config(db, config_id)
    if not success:
        raise HTTPException(status_code=404, detail="配置不存在")

    return success_response(data=None, message="删除成功", code=200)


@router.get(
    "/ai/api-configs/{config_id}/models",
    summary="获取模型列表",
    description="从AI服务商API获取可用的模型列表"
)
def get_models(
    config_id: int,
    db: Session = Depends(get_db)
):
    """获取模型列表"""
    try:
        models = AIService.get_models_from_api(db, config_id)
        model_list_response = ModelListResponse(
            models=models,
            total=len(models)
        )
        return success_response(data=model_list_response, message="获取成功", code=200)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# ==================== AI对话模板管理 ====================

@router.post(
    "/ai/chat-templates",
    summary="创建对话模板",
    description="创建新的AI对话模板，包含角色设定和系统提示词"
)
def create_chat_template(
    template_data: AIChatTemplateCreate,
    db: Session = Depends(get_db)
):
    """创建对话模板"""
    try:
        template = AIService.create_chat_template(db, template_data)
        template_response = AIChatTemplateResponse.model_validate(template)
        return Response(
            content=success_response(data=template_response, message="创建成功", code=201).model_dump_json(),
            status_code=201,
            media_type="application/json"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/ai/chat-templates",
    summary="获取对话模板列表",
    description="获取AI对话模板列表，支持分页、排序和过滤"
)
def get_chat_templates(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量"),
    sort_by: str = Query("created_at", description="排序字段"),
    sort_order: str = Query("desc", pattern="^(asc|desc)$", description="排序方向"),
    name: str = Query(None, description="模板名称过滤"),
    db: Session = Depends(get_db)
):
    """获取对话模板列表"""
    query_params = AIChatTemplateQueryParams(
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order,
        name=name
    )

    templates, total = AIService.get_chat_templates(db, query_params)
    total_pages = (total + page_size - 1) // page_size

    # 将SQLAlchemy模型列表转换为Pydantic模型列表
    template_items = [AIChatTemplateResponse.model_validate(t) for t in templates]

    list_response = AIChatTemplateListResponse(
        items=template_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

    return success_response(data=list_response, message="获取成功", code=200)


@router.put(
    "/ai/chat-templates/{template_id}",
    summary="更新对话模板",
    description="根据模板ID更新对话模板信息"
)
def update_chat_template(
    template_id: int,
    template_data: AIChatTemplateUpdate,
    db: Session = Depends(get_db)
):
    """更新对话模板"""
    template = AIService.update_chat_template(db, template_id, template_data)
    if not template:
        raise HTTPException(status_code=404, detail="模板不存在")

    template_response = AIChatTemplateResponse.model_validate(template)
    return success_response(data=template_response, message="更新成功", code=200)


@router.delete(
    "/ai/chat-templates/{template_id}",
    summary="删除对话模板",
    description="根据模板ID删除对话模板（软删除）"
)
def delete_chat_template(
    template_id: int,
    db: Session = Depends(get_db)
):
    """删除对话模板"""
    success = AIService.delete_chat_template(db, template_id)
    if not success:
        raise HTTPException(status_code=404, detail="模板不存在")

    return success_response(data=None, message="删除成功", code=200)


# ==================== AI对话会话管理 ====================

@router.post(
    "/ai/chat-sessions",
    summary="创建对话会话",
    description="创建新的AI对话会话"
)
def create_chat_session(
    session_data: AIChatSessionCreate,
    db: Session = Depends(get_db)
):
    """创建对话会话"""
    try:
        session = AIService.create_chat_session(db, session_data)
        session_response = AIChatSessionResponse.model_validate(session)
        return Response(
            content=success_response(data=session_response, message="创建成功", code=201).model_dump_json(),
            status_code=201,
            media_type="application/json"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/ai/chat-sessions",
    summary="获取对话会话列表",
    description="获取AI对话会话列表，支持分页、排序和过滤"
)
def get_chat_sessions(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量"),
    sort_by: str = Query("created_at", description="排序字段"),
    sort_order: str = Query("desc", pattern="^(asc|desc)$", description="排序方向"),
    template_id: int = Query(None, description="模板ID过滤"),
    api_config_id: int = Query(None, description="API配置ID过滤"),
    db: Session = Depends(get_db)
):
    """获取对话会话列表"""
    query_params = AIChatSessionQueryParams(
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order,
        template_id=template_id,
        api_config_id=api_config_id
    )

    sessions, total = AIService.get_chat_sessions(db, query_params)
    total_pages = (total + page_size - 1) // page_size

    # 将SQLAlchemy模型列表转换为Pydantic模型列表
    session_items = [AIChatSessionResponse.model_validate(s) for s in sessions]

    list_response = AIChatSessionListResponse(
        items=session_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

    return success_response(data=list_response, message="获取成功", code=200)


@router.put(
    "/ai/chat-sessions/{session_id}",
    summary="更新对话会话",
    description="根据会话ID更新对话会话信息"
)
def update_chat_session(
    session_id: int,
    session_data: AIChatSessionUpdate,
    db: Session = Depends(get_db)
):
    """更新对话会话"""
    session = AIService.update_chat_session(db, session_id, session_data)
    if not session:
        raise HTTPException(status_code=404, detail="会话不存在")

    session_response = AIChatSessionResponse.model_validate(session)
    return success_response(data=session_response, message="更新成功", code=200)


@router.delete(
    "/ai/chat-sessions/{session_id}",
    summary="删除对话会话",
    description="根据会话ID删除对话会话（软删除）"
)
def delete_chat_session(
    session_id: int,
    db: Session = Depends(get_db)
):
    """删除对话会话"""
    success = AIService.delete_chat_session(db, session_id)
    if not success:
        raise HTTPException(status_code=404, detail="会话不存在")

    return success_response(data=None, message="删除成功", code=200)


# ==================== AI对话消息管理 ====================

@router.post(
    "/ai/chat-sessions/{session_id}/messages",
    summary="发送消息",
    description="向指定对话会话发送消息，支持多轮对话"
)
def send_message(
    session_id: int,
    message_data: AIChatMessageCreate,
    db: Session = Depends(get_db)
):
    """发送消息"""
    import logging

    # 配置日志
    logger = logging.getLogger(__name__)

    try:
        # 保存用户消息
        logger.info(f"[Session {session_id}] 开始处理用户消息")
        user_message = AIService.create_chat_message(db, session_id, message_data)
        logger.info(f"[Session {session_id}] 用户消息已保存，消息ID: {user_message.id}")

        # 获取对话会话信息
        session = AIService.get_chat_session_by_id(db, session_id)
        if not session:
            logger.error(f"[Session {session_id}] 会话不存在")
            raise HTTPException(status_code=404, detail="会话不存在")
        logger.info(f"[Session {session_id}] 会话信息获取成功，API配置ID: {session.api_config_id}")

        # 获取API配置
        api_config = AIService.get_ai_config_by_id(db, session.api_config_id)
        if not api_config:
            logger.error(f"[Session {session_id}] API配置不存在，配置ID: {session.api_config_id}")
            raise HTTPException(status_code=404, detail="API配置不存在")
        logger.info(f"[Session {session_id}] API配置获取成功，服务商: {api_config.provider_name}")

        # 获取对话历史（用于上下文）
        messages, _ = AIService.get_chat_messages_by_session(
            db,
            session_id,
            AIChatMessageQueryParams(page=1, page_size=100, sort_by="created_at", sort_order="asc")
        )
        logger.info(f"[Session {session_id}] 获取到 {len(messages)} 条历史消息")

        # 构建消息历史
        chat_history = []
        if session.template_id:
            # 获取模板的系统提示词
            template = AIService.get_chat_template_by_id(db, session.template_id)
            if template and template.system_prompt:
                chat_history.append({
                    "role": "system",
                    "content": template.system_prompt
                })
                logger.info(f"[Session {session_id}] 已添加系统提示词，模板ID: {session.template_id}")

        # 添加历史消息
        for msg in messages:
            chat_history.append({
                "role": msg.role,
                "content": msg.content
            })

        # 调用OpenAI API
        logger.info(f"[Session {session_id}] 准备调用OpenAI API")
        logger.info(f"[Session {session_id}] 请求参数 - 模型: {message_data.model_name}, 消息数: {len(chat_history)}, 温度: 0.7")
        logger.info(f"[Session {session_id}] API URL: {api_config.api_url}")

        client = OpenAI(
            api_key=api_config.api_key,
            base_url=api_config.api_url
        )

        try:
            import time
            start_time = time.time()
            
            logger.info(f"[Session {session_id}] 开始发送请求到OpenAI API...")
            response = client.chat.completions.create(
                model=message_data.model_name,
                messages=chat_history,
                temperature=0.7
            )
            logger.info(f"[Session {session_id}] OpenAI API调用成功")

            # 计算耗时
            duration_ms = int((time.time() - start_time) * 1000)

            # 检查响应是否包含choices
            if not hasattr(response, 'choices') or response.choices is None:
                logger.error(f"[Session {session_id}] API响应中缺少choices字段")
                # 记录失败调用
                try:
                    AIService.create_ai_call_record(
                        db=db,
                        api_config_id=session.api_config_id,
                        call_type="chat",
                        model_name=message_data.model_name,
                        ai_response_raw=None,
                        prompt_used=str(chat_history),
                        status="failed",
                        error_message="API响应中缺少choices字段",
                        duration_ms=duration_ms
                    )
                except:
                    pass
                raise HTTPException(
                    status_code=500,
                    detail=f"AI API返回了无效的响应：响应中缺少choices字段。完整响应: {response}"
                )

            if len(response.choices) == 0:
                logger.error(f"[Session {session_id}] API响应中的choices为空列表")
                # 记录失败调用
                try:
                    AIService.create_ai_call_record(
                        db=db,
                        api_config_id=session.api_config_id,
                        call_type="chat",
                        model_name=message_data.model_name,
                        ai_response_raw=None,
                        prompt_used=str(chat_history),
                        status="failed",
                        error_message="API响应中的choices为空列表",
                        duration_ms=duration_ms
                    )
                except:
                    pass
                raise HTTPException(
                    status_code=500,
                    detail=f"AI API返回了无效的响应：choices为空列表。完整响应: {response}"
                )

            logger.info(f"[Session {session_id}] API返回了 {len(response.choices)} 个选择")
            logger.info(f"[Session {session_id}] 第一个选择的finish_reason: {response.choices[0].finish_reason}")

            # 获取AI回复内容
            if not hasattr(response.choices[0], 'message'):
                logger.error(f"[Session {session_id}] API响应中的choice缺少message字段")
                # 记录失败调用
                try:
                    AIService.create_ai_call_record(
                        db=db,
                        api_config_id=session.api_config_id,
                        call_type="chat",
                        model_name=message_data.model_name,
                        ai_response_raw=None,
                        prompt_used=str(chat_history),
                        status="failed",
                        error_message="API响应中的choice缺少message字段",
                        duration_ms=duration_ms
                    )
                except:
                    pass
                raise HTTPException(
                    status_code=500,
                    detail=f"AI API返回了无效的响应：choice中缺少message字段。完整响应: {response}"
                )

            ai_content = response.choices[0].message.content
            if ai_content is None:
                logger.warning(f"[Session {session_id}] AI返回的内容为None")
                ai_content = ""

            logger.info(f"[Session {session_id}] AI回复内容长度: {len(ai_content)} 字符")
            
            # 记录成功调用
            try:
                # 获取token使用情况
                prompt_tokens = None
                completion_tokens = None
                total_tokens = None
                if hasattr(response, 'usage') and response.usage:
                    prompt_tokens = response.usage.prompt_tokens
                    completion_tokens = response.usage.completion_tokens
                    total_tokens = response.usage.total_tokens
                
                AIService.create_ai_call_record(
                    db=db,
                    api_config_id=session.api_config_id,
                    call_type="chat",
                    model_name=message_data.model_name,
                    ai_response_raw=ai_content,
                    prompt_used=str(chat_history),
                    status="success",
                    prompt_tokens=prompt_tokens,
                    completion_tokens=completion_tokens,
                    total_tokens=total_tokens,
                    duration_ms=duration_ms
                )
                logger.info(f"[Session {session_id}] AI调用记录已保存")
            except Exception as record_error:
                logger.error(f"[Session {session_id}] 记录AI调用失败: {str(record_error)}")

        except HTTPException:
            raise
        except Exception as api_error:
            # 记录失败调用
            try:
                duration_ms = int((time.time() - start_time) * 1000)
                AIService.create_ai_call_record(
                    db=db,
                    api_config_id=session.api_config_id,
                    call_type="chat",
                    model_name=message_data.model_name,
                    ai_response_raw=None,
                    prompt_used=str(chat_history),
                    status="failed",
                    error_message=str(api_error),
                    duration_ms=duration_ms
                )
            except:
                pass
            logger.error(f"[Session {session_id}] OpenAI API调用失败: {str(api_error)}")
            import traceback
            logger.error(f"[Session {session_id}] API错误堆栈: {traceback.format_exc()}")
            raise HTTPException(
                status_code=500,
                detail=f"AI API调用失败: {str(api_error)}"
            )

        # 保存AI回复
        logger.info(f"[Session {session_id}] 准备保存AI回复")
        ai_message_data = AIChatMessageCreate(
            role="assistant",
            content=ai_content
        )
        ai_message = AIService.create_chat_message(db, session_id, ai_message_data)
        logger.info(f"[Session {session_id}] AI回复已保存，消息ID: {ai_message.id}")

        ai_message_response = AIChatMessageResponse.model_validate(ai_message)
        logger.info(f"[Session {session_id}] 消息处理完成")

        return Response(
            content=success_response(data=ai_message_response, message="消息发送成功", code=201).model_dump_json(),
            status_code=201,
            media_type="application/json"
        )
    except HTTPException:
        raise
    except Exception as e:
        import traceback
        logger.error(f"[Session {session_id}] 处理消息时发生未预期的错误: {str(e)}")
        logger.error(f"[Session {session_id}] 错误堆栈: {traceback.format_exc()}")
        error_detail = f"{str(e)}\n{traceback.format_exc()}"
        raise HTTPException(status_code=400, detail=error_detail)


@router.get(
    "/ai/chat-sessions/{session_id}/messages",
    summary="获取对话历史",
    description="获取指定对话会话的消息历史"
)
def get_chat_messages(
    session_id: int,
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量"),
    sort_by: str = Query("created_at", description="排序字段"),
    sort_order: str = Query("asc", pattern="^(asc|desc)$", description="排序方向"),
    role: str = Query(None, pattern="^(user|assistant|system)$", description="角色过滤"),
    db: Session = Depends(get_db)
):
    """获取对话历史"""
    query_params = AIChatMessageQueryParams(
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order,
        role=role
    )

    messages, total = AIService.get_chat_messages_by_session(db, session_id, query_params)
    total_pages = (total + page_size - 1) // page_size

    # 将SQLAlchemy模型列表转换为Pydantic模型列表
    message_items = [AIChatMessageResponse.model_validate(m) for m in messages]

    list_response = AIChatMessageListResponse(
        items=message_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

    return success_response(data=list_response, message="获取成功", code=200)


# ==================== AI生成器功能 ====================

@router.post(
    "/ai/inspiration-generator",
    summary="灵感生成器",
    description="根据用户输入的想法或关键词，生成故事情节或角色设定"
)
def generate_inspirations(
    request_data: InspirationGeneratorRequest,
    db: Session = Depends(get_db)
):
    """
    灵感生成器
    
    根据用户输入的想法或关键词，生成多个富有创意的故事情节或角色设定
    """
    try:
        # 调用服务生成灵感
        content = AIService.generate_inspirations(
            db=db,
            api_config_id=request_data.api_config_id,
            input_text=request_data.input,
            count=request_data.count,
            model_name=request_data.model_name or "gpt-3.5-turbo"
        )
        
        # 构建响应
        response_data = InspirationGeneratorResponse(content=content)
        
        return success_response(
            data=response_data,
            message="灵感生成成功",
            code=200
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/ai/worldview-generator",
    summary="世界观生成器",
    description="根据项目信息，生成完整的世界观设定"
)
def generate_worldview(
    request_data: WorldviewGeneratorRequest,
    db: Session = Depends(get_db)
):
    """
    世界观生成器
    
    根据项目信息，生成包含时代背景、地理环境、社会结构、文化风俗和内部逻辑规则的世界观设定
    """
    try:
        # 调用服务生成世界观
        worldview = AIService.generate_worldview(
            db=db,
            api_config_id=request_data.api_config_id,
            project_id=request_data.project_id,
            model_name=request_data.model_name or "gpt-3.5-turbo"
        )
        
        # 构建响应
        response_data = WorldviewGeneratorResponse(**worldview)
        
        return success_response(
            data=response_data,
            message="世界观生成成功",
            code=200
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/ai/character-generator",
    summary="角色生成器",
    description="根据项目信息和世界观，生成丰满立体的角色档案"
)
def generate_character(
    request_data: CharacterGeneratorRequest,
    db: Session = Depends(get_db)
):
    """
    角色生成器
    
    根据项目信息和世界观设定，生成包含姓名、外貌、性格、背景等信息的角色档案
    """
    try:
        # 调用服务生成角色
        character = AIService.generate_character(
            db=db,
            api_config_id=request_data.api_config_id,
            project_id=request_data.project_id,
            character_type=request_data.character_type or "protagonist",
            model_name=request_data.model_name or "gpt-3.5-turbo",
            custom_prompt=request_data.custom_prompt
        )
        
        # 构建响应
        response_data = CharacterGeneratorResponse(**character)
        
        return success_response(
            data=response_data,
            message="角色生成成功",
            code=200
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/ai/scene-generator",
    summary="场景生成器",
    description="根据项目信息、世界观和用户提示，生成详细的场景设定"
)
def generate_scene(
    request_data: SceneGeneratorRequest,
    db: Session = Depends(get_db)
):
    """
    场景生成器
    
    根据项目信息、世界观设定和用户提示，生成详细的场景设定
    """
    try:
        # 调用服务生成场景
        scenes = AIService.generate_scene(
            db=db,
            api_config_id=request_data.api_config_id,
            project_id=request_data.project_id,
            scene_type=request_data.scene_type,
            input_text=request_data.input,
            count=request_data.count,
            model_name=request_data.model_name or "gpt-3.5-turbo",
            custom_prompt=request_data.custom_prompt
        )
        
        # 构建响应
        response_data = SceneGeneratorResponse(scenes=scenes)
        
        return success_response(
            data=response_data,
            message="场景生成成功",
            code=200
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/ai/outline-generator",
    summary="大纲生成器",
    description="根据项目信息、世界观和角色，生成完整的故事大纲"
)
def generate_outline(
    request_data: OutlineGeneratorRequest,
    db: Session = Depends(get_db)
):
    """
    大纲生成器
    
    根据项目信息、世界观设定和角色信息，生成包含故事开端、发展、高潮和结局的大纲
    """
    try:
        # 调用服务生成大纲
        outline = AIService.generate_outline(
            db=db,
            api_config_id=request_data.api_config_id,
            project_id=request_data.project_id,
            character_ids=request_data.character_ids or [],
            model_name=request_data.model_name or "gpt-3.5-turbo"
        )
        
        # 构建响应
        response_data = OutlineGeneratorResponse(**outline)
        
        return success_response(
            data=response_data,
            message="大纲生成成功",
            code=200
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/ai/detailed-outline-generator",
    summary="细纲生成器",
    description="根据大纲信息，生成详细的章节细纲"
)
def generate_detailed_outline(
    request_data: DetailedOutlineGeneratorRequest,
    db: Session = Depends(get_db)
):
    """
    细纲生成器
    
    根据大纲信息，为指定数量的章节生成详细的细纲，包含章节标题、场景设置、情节发展等
    """
    try:
        # 调用服务生成细纲
        detailed_outlines = AIService.generate_detailed_outline(
            db=db,
            api_config_id=request_data.api_config_id,
            project_id=request_data.project_id,
            outline_id=request_data.outline_id,
            chapter_count=request_data.chapter_count,
            model_name=request_data.model_name or "gpt-3.5-turbo"
        )
        
        # 构建响应
        response_data = DetailedOutlineGeneratorResponse(detailed_outlines=detailed_outlines)
        
        return success_response(
            data=response_data,
            message="细纲生成成功",
            code=200
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/ai/chapter-generator",
    summary="章节生成器",
    description="根据细纲和前文内容，生成完整的章节内容"
)
def generate_chapter(
    request_data: ChapterGeneratorRequest,
    db: Session = Depends(get_db)
):
    """
    章节生成器
    
    根据细纲内容和前几章的上下文，撰写完整的章节内容
    """
    try:
        # 调用服务生成章节
        chapter = AIService.generate_chapter(
            db=db,
            api_config_id=request_data.api_config_id,
            project_id=request_data.project_id,
            detailed_outline_id=request_data.detailed_outline_id,
            context_chapter_count=request_data.context_chapter_count,
            future_outline_count=request_data.future_outline_count,
            model_name=request_data.model_name or "gpt-3.5-turbo"
        )
        
        # 构建响应
        response_data = ChapterGeneratorResponse(**chapter)
        
        return success_response(
            data=response_data,
            message="章节生成成功",
            code=200
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post(
    "/ai/chapter-generator-stream",
    summary="章节生成器（流式输出）",
    description="根据细纲和前文内容，实时生成完整的章节内容，使用流式输出"
)
def generate_chapter_stream(
    api_config_id: int = Body(..., embed=True, description="AI配置ID"),
    project_id: int = Body(..., embed=True, description="项目ID"),
    detailed_outline_id: int = Body(..., embed=True, description="细纲ID"),
    context_chapter_count: int = Body(0, embed=True, ge=0, le=10, description="前几章数量"),
    model_name: str = Body("gpt-3.5-turbo", embed=True, description="模型名称"),
    db: Session = Depends(get_db)
):
    """
    章节生成器（流式输出）
    
    根据细纲内容和前几章的上下文，实时撰写完整的章节内容
    使用流式输出，可以边生成边显示，避免超时
    """
    try:
        # 获取项目信息
        from app.services.project_service import ProjectService
        project = ProjectService.get_project_by_id(db, project_id)
        if not project:
            raise HTTPException(status_code=404, detail="项目不存在")
        
        project_info = {
            'name': project.name,
            'genre': project.genre or ''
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
            'internal_rules': worldview.internal_rules if worldview else ''
        }
        
        # 获取细纲信息
        from app.services.detailed_outline_service import DetailedOutlineService
        detailed_outline = DetailedOutlineService.get_detailed_outline_by_id(db, detailed_outline_id)
        if not detailed_outline:
            raise HTTPException(status_code=404, detail="细纲不存在")
        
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
        
        # 生成流式响应
        def generate():
            """生成流式响应"""
            try:
                for chunk in AIService.call_ai_api_stream(db, api_config_id, model_name, prompt):
                    # 发送内容片段
                    yield chunk
            except Exception as e:
                yield f"\n\n[错误]: {str(e)}"
        
        # 返回流式响应
        return StreamingResponse(
            generate(),
            media_type="text/plain",
            headers={
                "Cache-Control": "no-cache",
                "X-Accel-Buffering": "no"
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# ==================== AI调用记录管理 ====================

@router.get(
    "/ai/call-records",
    summary="获取AI调用记录列表",
    description="获取AI调用记录列表，支持分页、排序和过滤"
)
def get_ai_call_records(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量"),
    sort_by: str = Query("created_at", description="排序字段"),
    sort_order: str = Query("desc", pattern="^(asc|desc)$", description="排序方向"),
    call_type: str = Query(None, description="调用类型过滤"),
    status: str = Query(None, description="状态过滤"),
    project_id: int = Query(None, description="项目ID过滤"),
    api_config_id: int = Query(None, description="API配置ID过滤"),
    db: Session = Depends(get_db)
):
    """获取AI调用记录列表"""
    query_params = AICallRecordQueryParams(
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order,
        call_type=call_type,
        status=status,
        project_id=project_id,
        api_config_id=api_config_id
    )

    records, total = AIService.get_ai_call_records(db, query_params)
    total_pages = (total + page_size - 1) // page_size

    # 将SQLAlchemy模型列表转换为Pydantic模型列表
    record_items = [AICallRecordResponse.model_validate(r) for r in records]

    list_response = AICallRecordListResponse(
        items=record_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

    return success_response(data=list_response, message="获取成功", code=200)


@router.get(
    "/ai/call-records/{record_id}",
    summary="获取AI调用记录详情",
    description="根据记录ID获取AI调用记录详情"
)
def get_ai_call_record(
    record_id: int,
    db: Session = Depends(get_db)
):
    """获取AI调用记录详情"""
    record = AIService.get_ai_call_record_by_id(db, record_id)
    if not record:
        raise HTTPException(status_code=404, detail="记录不存在")

    record_response = AICallRecordResponse.model_validate(record)
    return success_response(data=record_response, message="获取成功", code=200)