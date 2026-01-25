"""
场景库管理API路由
提供场景的增删改查接口
"""

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.project_service import ProjectService
from app.services.scene_service import SceneService
from app.schemas.scene import (
    SceneCreate,
    SceneUpdate,
    SceneResponse,
    SceneListResponse,
    SceneQueryParams
)
from app.utils.response import success_response

# 创建路由器
router = APIRouter()


@router.post(
    "/projects/{project_id}/scenes",
    summary="新建场景",
    description="为指定项目创建场景，包含场景名称、描述、类型等信息"
)
def create_scene(
    project_id: int,
    scene_data: SceneCreate,
    db: Session = Depends(get_db)
):
    """
    新建场景

    Args:
        project_id: 项目ID
        scene_data: 创建场景的请求数据
        db: 数据库会话

    Returns:
        创建成功的场景信息

    Raises:
        HTTPException: 项目不存在或创建失败时抛出错误
    """
    # 检查项目是否存在
    if not ProjectService.project_exists(db, project_id):
        raise HTTPException(status_code=404, detail="项目不存在")

    try:
        scene = SceneService.create_scene(db, project_id, scene_data)
        scene_response = SceneResponse.model_validate(scene)
        return Response(
            content=success_response(data=scene_response, message="创建成功", code=201).model_dump_json(),
            status_code=201,
            media_type="application/json"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/scenes/{scene_id}",
    summary="获取场景详情",
    description="根据场景ID获取场景的详细信息"
)
def get_scene(
    scene_id: int,
    db: Session = Depends(get_db)
):
    """
    获取场景详情

    Args:
        scene_id: 场景ID
        db: 数据库会话

    Returns:
        场景详细信息

    Raises:
        HTTPException: 场景不存在时抛出404错误
    """
    scene = SceneService.get_scene_by_id(db, scene_id)
    if not scene:
        raise HTTPException(status_code=404, detail="场景不存在")

    scene_response = SceneResponse.model_validate(scene)
    return success_response(data=scene_response, message="获取成功", code=200)


@router.put(
    "/scenes/{scene_id}",
    summary="更新场景",
    description="根据场景ID更新场景信息（创建新版本）"
)
def update_scene(
    scene_id: int,
    scene_data: SceneUpdate,
    db: Session = Depends(get_db)
):
    """
    更新场景

    Args:
        scene_id: 场景ID
        scene_data: 更新场景的请求数据
        db: 数据库会话

    Returns:
        新版本的场景信息

    Raises:
        HTTPException: 场景不存在或更新失败时抛出错误
    """
    scene = SceneService.update_scene(db, scene_id, scene_data)
    if not scene:
        raise HTTPException(status_code=404, detail="场景不存在")

    scene_response = SceneResponse.model_validate(scene)
    return success_response(data=scene_response, message="更新成功", code=200)


@router.delete(
    "/scenes/{scene_id}",
    summary="删除场景",
    description="根据场景ID删除场景（软删除）"
)
def delete_scene(
    scene_id: int,
    db: Session = Depends(get_db)
):
    """
    删除场景

    Args:
        scene_id: 场景ID
        db: 数据库会话

    Returns:
        删除成功的响应

    Raises:
        HTTPException: 场景不存在或删除失败时抛出错误
    """
    success = SceneService.delete_scene(db, scene_id)
    if not success:
        raise HTTPException(status_code=404, detail="场景不存在")

    return success_response(data=None, message="删除成功", code=200)


@router.get(
    "/projects/{project_id}/scenes",
    summary="查询场景列表",
    description="获取指定项目的场景列表，支持分页、排序和类型过滤"
)
def get_scenes(
    project_id: int,
    page: int = Query(1, ge=1, description="页码，从1开始"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量，最大100"),
    sort_by: str = Query("created_at", description="排序字段"),
    sort_order: str = Query("desc", pattern="^(asc|desc)$", description="排序方向"),
    scene_type: str = Query(None, description="场景类型过滤"),
    db: Session = Depends(get_db)
):
    """
    查询场景列表

    Args:
        project_id: 项目ID
        page: 页码
        page_size: 每页数量
        sort_by: 排序字段
        sort_order: 排序方向
        scene_type: 场景类型过滤
        db: 数据库会话

    Returns:
        场景列表（包含分页信息）

    Raises:
        HTTPException: 项目不存在时抛出404错误
    """
    # 检查项目是否存在
    if not ProjectService.project_exists(db, project_id):
        raise HTTPException(status_code=404, detail="项目不存在")

    query_params = SceneQueryParams(
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order,
        scene_type=scene_type
    )

    scenes, total = SceneService.get_scenes_by_project(db, project_id, query_params)
    total_pages = (total + page_size - 1) // page_size

    # 将SQLAlchemy模型列表转换为Pydantic模型列表
    scene_items = [SceneResponse.model_validate(s) for s in scenes]

    list_response = SceneListResponse(
        items=scene_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

    return success_response(data=list_response, message="获取成功", code=200)