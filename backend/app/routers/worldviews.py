"""
世界观管理API路由
提供世界观的增删改查接口
"""

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.project_service import ProjectService
from app.services.worldview_service import WorldviewService
from app.schemas.worldview import (
    WorldviewCreate,
    WorldviewUpdate,
    WorldviewResponse,
    WorldviewListResponse,
    WorldviewQueryParams
)
from app.utils.response import success_response

# 创建路由器
router = APIRouter()


@router.post(
    "/projects/{project_id}/worldviews",
    summary="创建世界观",
    description="为指定项目创建世界观，包含时代背景、地理环境、社会结构等信息"
)
def create_worldview(
    project_id: int,
    worldview_data: WorldviewCreate,
    db: Session = Depends(get_db)
):
    """
    创建世界观
    
    Args:
        project_id: 项目ID
        worldview_data: 创建世界观的请求数据
        db: 数据库会话
        
    Returns:
        创建成功的世界观信息
        
    Raises:
        HTTPException: 项目不存在或创建失败时抛出错误
    """
    # 检查项目是否存在
    if not ProjectService.project_exists(db, project_id):
        raise HTTPException(status_code=404, detail="项目不存在")
    
    try:
        worldview = WorldviewService.create_worldview(db, project_id, worldview_data)
        # 将SQLAlchemy模型转换为Pydantic模型
        worldview_response = WorldviewResponse.model_validate(worldview)
        return Response(
            content=success_response(data=worldview_response, message="创建成功", code=201).model_dump_json(),
            status_code=201,
            media_type="application/json"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/worldviews/{worldview_id}",
    summary="获取世界观详情",
    description="根据世界观ID获取世界观的详细信息"
)
def get_worldview(
    worldview_id: int,
    db: Session = Depends(get_db)
):
    """
    获取世界观详情

    Args:
        worldview_id: 世界观ID
        db: 数据库会话

    Returns:
        世界观详细信息

    Raises:
        HTTPException: 世界观不存在时抛出404错误
    """
    worldview = WorldviewService.get_worldview_by_id(db, worldview_id)
    if not worldview:
        raise HTTPException(status_code=404, detail="世界观不存在")

    # 将SQLAlchemy模型转换为Pydantic模型
    worldview_response = WorldviewResponse.model_validate(worldview)
    return success_response(data=worldview_response, message="获取成功", code=200)


@router.put(
    "/worldviews/{worldview_id}",
    summary="更新世界观",
    description="根据世界观ID更新世界观信息（创建新版本）"
)
def update_worldview(
    worldview_id: int,
    worldview_data: WorldviewUpdate,
    db: Session = Depends(get_db)
):
    """
    更新世界观

    Args:
        worldview_id: 世界观ID
        worldview_data: 更新世界观的请求数据
        db: 数据库会话

    Returns:
        新版本的世界观信息

    Raises:
        HTTPException: 世界观不存在或更新失败时抛出错误
    """
    worldview = WorldviewService.update_worldview(db, worldview_id, worldview_data)
    if not worldview:
        raise HTTPException(status_code=404, detail="世界观不存在")

    # 将SQLAlchemy模型转换为Pydantic模型
    worldview_response = WorldviewResponse.model_validate(worldview)
    return success_response(data=worldview_response, message="更新成功", code=200)


@router.delete(
    "/worldviews/{worldview_id}",
    summary="删除世界观",
    description="根据世界观ID删除世界观（软删除）"
)
def delete_worldview(
    worldview_id: int,
    db: Session = Depends(get_db)
):
    """
    删除世界观
    
    Args:
        worldview_id: 世界观ID
        db: 数据库会话
        
    Returns:
        删除成功的响应
        
    Raises:
        HTTPException: 世界观不存在或删除失败时抛出错误
    """
    success = WorldviewService.delete_worldview(db, worldview_id)
    if not success:
        raise HTTPException(status_code=404, detail="世界观不存在")
    
    return success_response(data=None, message="删除成功")


@router.get(
    "/projects/{project_id}/worldviews",
    summary="查询历史世界观列表",
    description="获取指定项目的历史世界观列表，支持分页和排序"
)
def get_worldviews(
    project_id: int,
    page: int = Query(1, ge=1, description="页码，从1开始"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量，最大100"),
    sort_by: str = Query("created_at", description="排序字段"),
    sort_order: str = Query("desc", pattern="^(asc|desc)$", description="排序方向"),
    db: Session = Depends(get_db)
):
    """
    查询历史世界观列表

    Args:
        project_id: 项目ID
        page: 页码
        page_size: 每页数量
        sort_by: 排序字段
        sort_order: 排序方向
        db: 数据库会话

    Returns:
        世界观列表（包含分页信息）

    Raises:
        HTTPException: 项目不存在时抛出404错误
    """
    # 检查项目是否存在
    if not ProjectService.project_exists(db, project_id):
        raise HTTPException(status_code=404, detail="项目不存在")

    query_params = WorldviewQueryParams(
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order
    )

    worldviews, total = WorldviewService.get_worldviews_by_project(db, project_id, query_params)
    total_pages = (total + page_size - 1) // page_size

    # 将SQLAlchemy模型列表转换为Pydantic模型列表
    worldview_items = [WorldviewResponse.model_validate(w) for w in worldviews]

    list_response = WorldviewListResponse(
        items=worldview_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

    return success_response(data=list_response, message="获取成功", code=200)