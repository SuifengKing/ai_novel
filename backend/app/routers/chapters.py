"""
章节管理API路由
提供章节的增删改查接口
"""

from fastapi import APIRouter, Depends, HTTPException, Query, Response
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.project_service import ProjectService
from app.services.chapter_service import ChapterService
from app.schemas.chapter import (
    ChapterCreate,
    ChapterUpdate,
    ChapterResponse,
    ChapterListResponse,
    ChapterQueryParams
)
from app.utils.response import success_response

# 创建路由器
router = APIRouter()


@router.post(
    "/projects/{project_id}/chapters",
    summary="创建章节",
    description="为指定项目创建章节，包含章节序号、标题和内容"
)
def create_chapter(
    project_id: int,
    chapter_data: ChapterCreate,
    db: Session = Depends(get_db)
):
    """
    创建章节

    Args:
        project_id: 项目ID
        chapter_data: 创建章节的请求数据
        db: 数据库会话

    Returns:
        创建成功的章节信息

    Raises:
        HTTPException: 项目不存在或创建失败时抛出错误
    """
    # 检查项目是否存在
    if not ProjectService.project_exists(db, project_id):
        raise HTTPException(status_code=404, detail="项目不存在")

    try:
        chapter = ChapterService.create_chapter(db, project_id, chapter_data)
        chapter_response = ChapterResponse.model_validate(chapter)
        return Response(
            content=success_response(data=chapter_response, message="创建成功", code=201).model_dump_json(),
            status_code=201,
            media_type="application/json"
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get(
    "/chapters/{chapter_id}",
    summary="获取章节详情",
    description="根据章节ID获取章节的详细信息"
)
def get_chapter(
    chapter_id: int,
    db: Session = Depends(get_db)
):
    """
    获取章节详情

    Args:
        chapter_id: 章节ID
        db: 数据库会话

    Returns:
        章节详细信息

    Raises:
        HTTPException: 章节不存在时抛出404错误
    """
    chapter = ChapterService.get_chapter_by_id(db, chapter_id)
    if not chapter:
        raise HTTPException(status_code=404, detail="章节不存在")

    chapter_response = ChapterResponse.model_validate(chapter)
    return success_response(data=chapter_response, message="获取成功", code=200)


@router.put(
    "/chapters/{chapter_id}",
    summary="更新章节",
    description="根据章节ID更新章节信息（创建新版本）"
)
def update_chapter(
    chapter_id: int,
    chapter_data: ChapterUpdate,
    db: Session = Depends(get_db)
):
    """
    更新章节

    Args:
        chapter_id: 章节ID
        chapter_data: 更新章节的请求数据
        db: 数据库会话

    Returns:
        新版本的章节信息

    Raises:
        HTTPException: 章节不存在或更新失败时抛出错误
    """
    chapter = ChapterService.update_chapter(db, chapter_id, chapter_data)
    if not chapter:
        raise HTTPException(status_code=404, detail="章节不存在")

    chapter_response = ChapterResponse.model_validate(chapter)
    return success_response(data=chapter_response, message="更新成功", code=200)


@router.delete(
    "/chapters/{chapter_id}",
    summary="删除章节",
    description="根据章节ID删除章节（软删除）"
)
def delete_chapter(
    chapter_id: int,
    db: Session = Depends(get_db)
):
    """
    删除章节

    Args:
        chapter_id: 章节ID
        db: 数据库会话

    Returns:
        删除成功的响应

    Raises:
        HTTPException: 章节不存在或删除失败时抛出错误
    """
    success = ChapterService.delete_chapter(db, chapter_id)
    if not success:
        raise HTTPException(status_code=404, detail="章节不存在")

    return success_response(data=None, message="删除成功", code=200)


@router.get(
    "/projects/{project_id}/chapters",
    summary="获取章节列表",
    description="获取指定项目的章节列表，支持分页、排序和大纲/细纲过滤"
)
def get_chapters(
    project_id: int,
    page: int = Query(1, ge=1, description="页码，从1开始"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量，最大100"),
    sort_by: str = Query("chapter_number", description="排序字段"),
    sort_order: str = Query("asc", pattern="^(asc|desc)$", description="排序方向"),
    outline_id: int = Query(None, description="大纲ID过滤"),
    detailed_outline_id: int = Query(None, description="细纲ID过滤"),
    db: Session = Depends(get_db)
):
    """
    获取章节列表

    Args:
        project_id: 项目ID
        page: 页码
        page_size: 每页数量
        sort_by: 排序字段
        sort_order: 排序方向
        outline_id: 大纲ID过滤
        detailed_outline_id: 细纲ID过滤
        db: 数据库会话

    Returns:
        章节列表（包含分页信息）

    Raises:
        HTTPException: 项目不存在时抛出404错误
    """
    # 检查项目是否存在
    if not ProjectService.project_exists(db, project_id):
        raise HTTPException(status_code=404, detail="项目不存在")

    query_params = ChapterQueryParams(
        page=page,
        page_size=page_size,
        sort_by=sort_by,
        sort_order=sort_order,
        outline_id=outline_id,
        detailed_outline_id=detailed_outline_id
    )

    chapters, total = ChapterService.get_chapters_by_project(db, project_id, query_params)
    total_pages = (total + page_size - 1) // page_size

    # 将SQLAlchemy模型列表转换为Pydantic模型列表
    chapter_items = [ChapterResponse.model_validate(c) for c in chapters]

    list_response = ChapterListResponse(
        items=chapter_items,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )

    return success_response(data=list_response, message="获取成功", code=200)