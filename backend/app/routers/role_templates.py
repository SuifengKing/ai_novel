# -*- coding: utf-8 -*-
"""
角色模板API路由
提供角色模板的增删改查接口
支持版本历史管理和系统模板保护
"""

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.role_template_service import RoleTemplateService
from app.schemas.role_template import (
    RoleTemplateCreate,
    RoleTemplateUpdate,
    RoleTemplateResponse,
    RoleTemplateListResponse,
    RoleTemplateVersionListResponse,
    RoleTemplateVersionResponse,
    RoleTemplateQueryParams
)
from app.utils.response import success_response

# 创建路由器
router = APIRouter()


# ==================== 角色模板管理 ====================

@router.post(
    "/ai/role-templates",
    summary="创建角色模板",
    description="创建新的角色模板，包含角色定义和系统提示词"
)
def create_role_template(
    template_data: RoleTemplateCreate,
    db: Session = Depends(get_db)
):
    """
    创建角色模板
    
    Args:
        template_data: 创建模板的请求数据
        db: 数据库会话
        
    Returns:
        创建成功的模板信息
    """
    try:
        template = RoleTemplateService.create_role_template(db, template_data)
        template_response = RoleTemplateResponse.model_validate(template)
        return Response(
            content=success_response(data=template_response, message="创建成功", code=201).model_dump_json(),
            status_code=201,
            media_type="application/json"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/ai/role-templates",
    summary="获取角色模板列表",
    description="获取角色模板列表（仅当前版本），支持分页、排序和过滤"
)
def get_role_templates(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量"),
    sort_by: str = Query("created_at", description="排序字段"),
    sort_order: str = Query("desc", pattern="^(asc|desc)$", description="排序方向"),
    name: str = Query(None, description="模板名称过滤"),
    default_for: str = Query(None, description="生成器类型过滤"),
    is_active: bool = Query(None, description="是否启用过滤"),
    is_system: bool = Query(None, description="是否系统模板过滤"),
    db: Session = Depends(get_db)
):
    """
    获取角色模板列表
    
    仅返回当前版本（is_current=True）的模板
    
    Args:
        page: 页码
        page_size: 每页数量
        sort_by: 排序字段
        sort_order: 排序方向
        name: 模板名称过滤
        default_for: 生成器类型过滤
        is_active: 是否启用过滤
        is_system: 是否系统模板过滤
        db: 数据库会话
        
    Returns:
        分页的角色模板列表
    """
    query_params = RoleTemplateQueryParams(
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order,
        name=name,
        default_for=default_for,
        is_active=is_active,
        is_system=is_system
    )

    templates, total = RoleTemplateService.get_role_templates(db, query_params)
    total_pages = (total + page_size - 1) // page_size

    # 将SQLAlchemy模型列表转换为Pydantic模型列表
    template_items = [RoleTemplateResponse.model_validate(t) for t in templates]

    list_response = RoleTemplateListResponse(
        items=template_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

    return success_response(data=list_response, message="获取成功", code=200)


@router.get(
    "/ai/role-templates/{template_id}",
    summary="获取角色模板详情",
    description="根据模板ID获取角色模板详情"
)
def get_role_template(
    template_id: int,
    db: Session = Depends(get_db)
):
    """
    获取角色模板详情
    
    Args:
        template_id: 模板ID
        db: 数据库会话
        
    Returns:
        模板详细信息
    """
    template = RoleTemplateService.get_role_template_by_id(db, template_id)
    if not template:
        raise HTTPException(status_code=404, detail="模板不存在")

    template_response = RoleTemplateResponse.model_validate(template)
    return success_response(data=template_response, message="获取成功", code=200)


@router.get(
    "/ai/role-templates/generator/{generator_type}",
    summary="获取生成器的默认角色模板",
    description="根据生成器类型获取默认角色模板（当前版本）"
)
def get_default_role_template(
    generator_type: str,
    db: Session = Depends(get_db)
):
    """
    获取生成器的默认角色模板
    
    Args:
        generator_type: 生成器类型（如：inspiration、worldview、character等）
        db: 数据库会话
        
    Returns:
        默认模板信息
    """
    template = RoleTemplateService.get_default_role_template_by_generator(db, generator_type)
    if not template:
        raise HTTPException(status_code=404, detail=f"生成器 '{generator_type}' 没有配置默认角色模板")

    template_response = RoleTemplateResponse.model_validate(template)
    return success_response(data=template_response, message="获取成功", code=200)


@router.put(
    "/ai/role-templates/{template_id}",
    summary="更新角色模板",
    description="更新角色模板（创建新版本，原版本保留为历史）"
)
def update_role_template(
    template_id: int,
    template_data: RoleTemplateUpdate,
    db: Session = Depends(get_db)
):
    """
    更新角色模板
    
    更新时会自动创建新版本，原版本保留为历史记录
    
    Args:
        template_id: 模板ID
        template_data: 更新模板的请求数据
        db: 数据库会话
        
    Returns:
        更新后的模板信息（新版本）
    """
    try:
        template = RoleTemplateService.update_role_template(db, template_id, template_data)
        if not template:
            raise HTTPException(status_code=404, detail="模板不存在")

        template_response = RoleTemplateResponse.model_validate(template)
        return success_response(data=template_response, message="更新成功", code=200)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete(
    "/ai/role-templates/{template_id}",
    summary="删除角色模板",
    description="删除角色模板（软删除所有版本）。注意：系统模板禁止删除"
)
def delete_role_template(
    template_id: int,
    db: Session = Depends(get_db)
):
    """
    删除角色模板（软删除所有版本）
    
    注意：系统预设模板禁止删除
    
    Args:
        template_id: 模板ID
        db: 数据库会话
        
    Returns:
        删除结果
    """
    try:
        success = RoleTemplateService.delete_role_template(db, template_id)
        if not success:
            raise HTTPException(status_code=404, detail="模板不存在")

        return success_response(data=None, message="删除成功", code=200)
    except Exception as e:
        if "系统预设模板禁止删除" in str(e):
            raise HTTPException(status_code=403, detail=str(e))
        raise HTTPException(status_code=400, detail=str(e))


# ==================== 版本历史管理 ====================

@router.get(
    "/ai/role-templates/{template_id}/versions",
    summary="获取模板版本历史",
    description="获取指定模板的所有历史版本"
)
def get_template_versions(
    template_id: int,
    db: Session = Depends(get_db)
):
    """
    获取模板版本历史
    
    返回该模板的所有历史版本，按版本号降序排列
    
    Args:
        template_id: 模板ID（可以是任意版本）
        db: 数据库会话
        
    Returns:
        版本历史列表
    """
    # 先获取模板以获取 template_key
    template = RoleTemplateService.get_role_template_by_id(db, template_id)
    if not template:
        raise HTTPException(status_code=404, detail="模板不存在")
    
    # 获取所有版本
    versions = RoleTemplateService.get_template_versions(db, template.template_key)
    
    # 找到当前版本号
    current_version = next((v.version for v in versions if v.is_current), 1)
    
    # 转换为响应格式
    version_items = [RoleTemplateVersionResponse.model_validate(v) for v in versions]
    
    response = RoleTemplateVersionListResponse(
        template_key=template.template_key,
        current_version=current_version,
        versions=version_items
    )
    
    return success_response(data=response, message="获取成功", code=200)


@router.post(
    "/ai/role-templates/{template_id}/rollback",
    summary="回滚到指定版本",
    description="将模板回滚到指定的历史版本"
)
def rollback_template_version(
    template_id: int,
    db: Session = Depends(get_db)
):
    """
    回滚到指定版本
    
    将指定的历史版本设置为当前版本
    
    Args:
        template_id: 目标版本的模板ID
        db: 数据库会话
        
    Returns:
        回滚后的当前版本信息
    """
    try:
        template = RoleTemplateService.rollback_to_version(db, template_id)
        if not template:
            raise HTTPException(status_code=404, detail="模板不存在")

        template_response = RoleTemplateResponse.model_validate(template)
        return success_response(data=template_response, message="回滚成功", code=200)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# ==================== 系统模板管理 ====================

@router.post(
    "/ai/role-templates/{template_key}/reset",
    summary="重置系统模板",
    description="将系统模板重置为默认值"
)
def reset_system_template(
    template_key: str,
    db: Session = Depends(get_db)
):
    """
    重置系统模板
    
    将指定的系统模板重置为默认内容（创建新版本）
    
    Args:
        template_key: 模板标识键（如：inspiration-default）
        db: 数据库会话
        
    Returns:
        重置后的模板信息
    """
    try:
        template = RoleTemplateService.reset_system_template(db, template_key)
        if not template:
            raise HTTPException(status_code=404, detail=f"模板 '{template_key}' 不存在")

        template_response = RoleTemplateResponse.model_validate(template)
        return success_response(data=template_response, message="重置成功", code=200)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))