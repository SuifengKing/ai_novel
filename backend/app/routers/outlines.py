"""
大纲管理API路由
提供大纲的增删改查接口
"""

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.project_service import ProjectService
from app.services.outline_service import OutlineService
from app.schemas.outline import (
    OutlineCreate,
    OutlineUpdate,
    OutlineResponse,
    OutlineListResponse,
    OutlineQueryParams
)
from app.utils.response import success_response

# 创建路由器
router = APIRouter()


@router.post(
    "/projects/{project_id}/outlines",
    summary="创建大纲",
    description="为指定项目创建大纲，包含大纲内容和结构信息"
)
def create_outline(
    project_id: int,
    outline_data: OutlineCreate,
    db: Session = Depends(get_db)
):
    """
    创建大纲

    Args:
        project_id: 项目ID
        outline_data: 创建大纲的请求数据
        db: 数据库会话

    Returns:
        创建成功的大纲信息

    Raises:
        HTTPException: 项目不存在或创建失败时抛出错误
    """
    # 检查项目是否存在
    if not ProjectService.project_exists(db, project_id):
        raise HTTPException(status_code=404, detail="项目不存在")

    try:
        outline = OutlineService.create_outline(db, project_id, outline_data)
        outline_response = OutlineResponse.model_validate(outline)
        return Response(
            content=success_response(data=outline_response, message="创建成功", code=201).model_dump_json(),
            status_code=201,
            media_type="application/json"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/outlines/{outline_id}",
    summary="获取大纲详情",
    description="根据大纲ID获取大纲的详细信息"
)
def get_outline(
    outline_id: int,
    db: Session = Depends(get_db)
):
    """
    获取大纲详情

    Args:
        outline_id: 大纲ID
        db: 数据库会话

    Returns:
        大纲详细信息

    Raises:
        HTTPException: 大纲不存在时抛出404错误
    """
    outline = OutlineService.get_outline_by_id(db, outline_id)
    if not outline:
        raise HTTPException(status_code=404, detail="大纲不存在")

    outline_response = OutlineResponse.model_validate(outline)
    return success_response(data=outline_response, message="获取成功", code=200)


@router.put(
    "/outlines/{outline_id}",
    summary="更新大纲",
    description="根据大纲ID更新大纲信息，支持激活状态切换"
)
def update_outline(
    outline_id: int,
    outline_data: OutlineUpdate,
    db: Session = Depends(get_db)
):
    """
    更新大纲

    Args:
        outline_id: 大纲ID
        outline_data: 更新大纲的请求数据
        db: 数据库会话

    Returns:
        更新后的大纲信息

    Raises:
        HTTPException: 大纲不存在或更新失败时抛出错误
    """
    outline = OutlineService.update_outline(db, outline_id, outline_data)
    if not outline:
        raise HTTPException(status_code=404, detail="大纲不存在")

    outline_response = OutlineResponse.model_validate(outline)
    return success_response(data=outline_response, message="更新成功", code=200)


@router.delete(
    "/outlines/{outline_id}",
    summary="删除大纲",
    description="根据大纲ID删除大纲（软删除）"
)
def delete_outline(
    outline_id: int,
    db: Session = Depends(get_db)
):
    """
    删除大纲

    Args:
        outline_id: 大纲ID
        db: 数据库会话

    Returns:
        删除成功的响应

    Raises:
        HTTPException: 大纲不存在或删除失败时抛出错误
    """
    success = OutlineService.delete_outline(db, outline_id)
    if not success:
        raise HTTPException(status_code=404, detail="大纲不存在")

    return success_response(data=None, message="删除成功", code=200)


@router.get(
    "/projects/{project_id}/outlines",
    summary="查询历史大纲记录",
    description="获取指定项目的历史大纲记录，支持分页和排序"
)
def get_outlines(
    project_id: int,
    page: int = Query(1, ge=1, description="页码，从1开始"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量，最大100"),
    sort_by: str = Query("created_at", description="排序字段"),
    sort_order: str = Query("desc", pattern="^(asc|desc)$", description="排序方向"),
    db: Session = Depends(get_db)
):
    """
    查询历史大纲记录

    Args:
        project_id: 项目ID
        page: 页码
        page_size: 每页数量
        sort_by: 排序字段
        sort_order: 排序方向
        db: 数据库会话

    Returns:
        大纲列表（包含分页信息）

    Raises:
        HTTPException: 项目不存在时抛出404错误
    """
    # 检查项目是否存在
    if not ProjectService.project_exists(db, project_id):
        raise HTTPException(status_code=404, detail="项目不存在")

    query_params = OutlineQueryParams(
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order
    )

    outlines, total = OutlineService.get_outlines_by_project(db, project_id, query_params)
    total_pages = (total + page_size - 1) // page_size

    # 将SQLAlchemy模型列表转换为Pydantic模型列表
    outline_items = [OutlineResponse.model_validate(o) for o in outlines]

    list_response = OutlineListResponse(
        items=outline_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

    return success_response(data=list_response, message="获取成功", code=200)