"""
AI功能API路由
提供AI配置、对话和生成器功能接口
"""

from fastapi import APIRouter, Depends, HTTPException, Query, Response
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
    sort_order: str = Query("desc", regex="^(asc|desc)$", description="排序方向"),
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
    sort_order: str = Query("desc", regex="^(asc|desc)$", description="排序方向"),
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
    sort_order: str = Query("desc", regex="^(asc|desc)$", description="排序方向"),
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
            logger.info(f"[Session {session_id}] 开始发送请求到OpenAI API...")
            response = client.chat.completions.create(
                model=message_data.model_name,
                messages=chat_history,
                temperature=0.7
            )
            logger.info(f"[Session {session_id}] OpenAI API调用成功")

            # 检查响应是否包含choices
            if not hasattr(response, 'choices') or response.choices is None:
                logger.error(f"[Session {session_id}] API响应中缺少choices字段")
                raise HTTPException(
                    status_code=500,
                    detail=f"AI API返回了无效的响应：响应中缺少choices字段。完整响应: {response}"
                )

            if len(response.choices) == 0:
                logger.error(f"[Session {session_id}] API响应中的choices为空列表")
                raise HTTPException(
                    status_code=500,
                    detail=f"AI API返回了无效的响应：choices为空列表。完整响应: {response}"
                )

            logger.info(f"[Session {session_id}] API返回了 {len(response.choices)} 个选择")
            logger.info(f"[Session {session_id}] 第一个选择的finish_reason: {response.choices[0].finish_reason}")

            # 获取AI回复内容
            if not hasattr(response.choices[0], 'message'):
                logger.error(f"[Session {session_id}] API响应中的choice缺少message字段")
                raise HTTPException(
                    status_code=500,
                    detail=f"AI API返回了无效的响应：choice中缺少message字段。完整响应: {response}"
                )

            ai_content = response.choices[0].message.content
            if ai_content is None:
                logger.warning(f"[Session {session_id}] AI返回的内容为None")
                ai_content = ""

            logger.info(f"[Session {session_id}] AI回复内容长度: {len(ai_content)} 字符")

        except HTTPException:
            raise
        except Exception as api_error:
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
    sort_order: str = Query("asc", regex="^(asc|desc)$", description="排序方向"),
    role: str = Query(None, regex="^(user|assistant|system)$", description="角色过滤"),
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