"""
角色管理API路由
提供角色的增删改查接口
"""

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.project_service import ProjectService
from app.services.character_service import CharacterService
from app.schemas.character import (
    CharacterCreate,
    CharacterUpdate,
    CharacterResponse,
    CharacterListResponse,
    CharacterQueryParams
)
from app.utils.response import success_response

# 创建路由器
router = APIRouter()


@router.post(
    "/projects/{project_id}/characters",
    summary="创建角色",
    description="为指定项目创建角色，包含角色姓名、年龄、外貌、性格等信息"
)
def create_character(
    project_id: int,
    character_data: CharacterCreate,
    db: Session = Depends(get_db)
):
    """
    创建角色

    Args:
        project_id: 项目ID
        character_data: 创建角色的请求数据
        db: 数据库会话

    Returns:
        创建成功的角色信息

    Raises:
        HTTPException: 项目不存在或创建失败时抛出错误
    """
    # 检查项目是否存在
    if not ProjectService.project_exists(db, project_id):
        raise HTTPException(status_code=404, detail="项目不存在")

    try:
        character = CharacterService.create_character(db, project_id, character_data)
        character_response = CharacterResponse.model_validate(character)
        return Response(
            content=success_response(data=character_response, message="创建成功", code=201).model_dump_json(),
            status_code=201,
            media_type="application/json"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/characters/{character_id}",
    summary="获取角色详情",
    description="根据角色ID获取角色的详细信息"
)
def get_character(
    character_id: int,
    db: Session = Depends(get_db)
):
    """
    获取角色详情

    Args:
        character_id: 角色ID
        db: 数据库会话

    Returns:
        角色详细信息

    Raises:
        HTTPException: 角色不存在时抛出404错误
    """
    character = CharacterService.get_character_by_id(db, character_id)
    if not character:
        raise HTTPException(status_code=404, detail="角色不存在")

    character_response = CharacterResponse.model_validate(character)
    return success_response(data=character_response, message="获取成功", code=200)


@router.put(
    "/characters/{character_id}",
    summary="更新角色",
    description="根据角色ID更新角色信息（创建新版本）"
)
def update_character(
    character_id: int,
    character_data: CharacterUpdate,
    db: Session = Depends(get_db)
):
    """
    更新角色

    Args:
        character_id: 角色ID
        character_data: 更新角色的请求数据
        db: 数据库会话

    Returns:
        新版本的角色信息

    Raises:
        HTTPException: 角色不存在或更新失败时抛出错误
    """
    character = CharacterService.update_character(db, character_id, character_data)
    if not character:
        raise HTTPException(status_code=404, detail="角色不存在")

    character_response = CharacterResponse.model_validate(character)
    return success_response(data=character_response, message="更新成功", code=200)


@router.delete(
    "/characters/{character_id}",
    summary="删除角色",
    description="根据角色ID删除角色（软删除）"
)
def delete_character(
    character_id: int,
    db: Session = Depends(get_db)
):
    """
    删除角色

    Args:
        character_id: 角色ID
        db: 数据库会话

    Returns:
        删除成功的响应

    Raises:
        HTTPException: 角色不存在或删除失败时抛出错误
    """
    success = CharacterService.delete_character(db, character_id)
    if not success:
        raise HTTPException(status_code=404, detail="角色不存在")

    return success_response(data=None, message="删除成功", code=200)


@router.get(
    "/projects/{project_id}/characters",
    summary="查询角色列表",
    description="获取指定项目的角色列表，支持分页和排序"
)
def get_characters(
    project_id: int,
    page: int = Query(1, ge=1, description="页码，从1开始"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量，最大100"),
    sort_by: str = Query("created_at", description="排序字段"),
    sort_order: str = Query("desc", pattern="^(asc|desc)$", description="排序方向"),
    db: Session = Depends(get_db)
):
    """
    查询角色列表

    Args:
        project_id: 项目ID
        page: 页码
        page_size: 每页数量
        sort_by: 排序字段
        sort_order: 排序方向
        db: 数据库会话

    Returns:
        角色列表（包含分页信息）

    Raises:
        HTTPException: 项目不存在时抛出404错误
    """
    # 检查项目是否存在
    if not ProjectService.project_exists(db, project_id):
        raise HTTPException(status_code=404, detail="项目不存在")

    query_params = CharacterQueryParams(
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order
    )

    characters, total = CharacterService.get_characters_by_project(db, project_id, query_params)
    total_pages = (total + page_size - 1) // page_size

    # 将SQLAlchemy模型列表转换为Pydantic模型列表
    character_items = [CharacterResponse.model_validate(c) for c in characters]

    list_response = CharacterListResponse(
        items=character_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

    return success_response(data=list_response, message="获取成功", code=200)